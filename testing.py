import subprocess
import torch
from pathlib import Path
from transformers import AutoTokenizer, AutoModelForCausalLM
MODEL = "codellama/CodeLlama-7b-Instruct-hf"
print("Loading LLM...")
tokenizer = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(
    MODEL,
    device_map="auto",
    torch_dtype=torch.float16
)

print("LLM loaded")

def run_symbolic_analysis(contract_path, contract_name):

    print("\nRunning symbolic analysis...")

    cmd = [
        "./definery-see",
        "-symexe-main",
        contract_path,
        contract_name
    ]

    subprocess.run(cmd, check=True)

    print("Symbolic analysis completed")


def load_failing_traces(contract_name):

    trace_dir = Path(f"./experiments/{contract_name}/invalid_0")

    traces = []

    if trace_dir.exists():

        for f in trace_dir.iterdir():

            try:
                traces.append(open(f).read())
            except:
                pass

    return traces


def compile_contract(path):

    result = subprocess.run(
        ["solc", "--bin", path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    return result.returncode == 0


def run_testcases(contract_name):

    print("Running test cases")

    cmd = [
        "./definery-see",
        "-symexe-check",
        f"./contracts/{contract_name}.sol",
        contract_name
    ]

    result = subprocess.run(cmd)

    return result.returncode == 0


def equivalence_check(contract_name, patched_file):

    print("Running equivalence check")

    cmd = [
        "./definery-see",
        "-symexe-eqcheck",
        patched_file,
        contract_name
    ]

    result = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    output = result.stdout.decode()

    if "EQUIVALENT" in output and "Not Equivalent" not in output:
        return True

    return False



def generate_patch(contract_path, traces, previous_patches, attempt):

    code = open(contract_path).read()

    prompt = f"""
You are an automated Solidity repair engine.

Fix the smart contract.

Failing traces:
{traces}

Previous failed patches:
{previous_patches}

Rules:

- Preserve harness functions
- Only fix vulnerable logic
- Do not remove correct functionality
- Return ONLY the full corrected Solidity file
"""

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    with torch.no_grad():

        outputs = model.generate(
            **inputs,
            max_new_tokens=1500,
            temperature=0.2,
            do_sample=False
        )

    patched_code = tokenizer.decode(outputs[0], skip_special_tokens=True)

    patched_path = contract_path.replace(".sol", f"_patch_{attempt}.sol")

    with open(patched_path, "w") as f:
        f.write(patched_code)

    return patched_path


def repair_pipeline(contract_path):

    contract_name = Path(contract_path).stem


    run_symbolic_analysis(contract_path, contract_name)


    traces = load_failing_traces(contract_name)

    print("Failing traces found:", len(traces))

    previous_patches = []

    attempt = 0


    while True:

        print(f"\n========== Patch Attempt {attempt} ==========")

        patched_file = generate_patch(
            contract_path,
            traces,
            previous_patches,
            attempt
        )

        if not compile_contract(patched_file):

            print("Compilation failed")

            previous_patches.append(open(patched_file).read())

            attempt += 1
            continue

        print("Compilation successful")


        if not run_testcases(contract_name):

            print("Test cases failed")

            previous_patches.append(open(patched_file).read())

            attempt += 1
            continue

        print("Test cases passed")


        if equivalence_check(contract_name, patched_file):

            print("\nCorrect patch found!")

            print("Patched contract:", patched_file)

            return patched_file

        else:

            print("Patch not equivalent")

            previous_patches.append(open(patched_file).read())

            attempt += 1



if __name__ == "__main__":

    contract = "./contracts/iToken.sol"

    result = repair_pipeline(contract)

    print("\nFinal Result:", result)