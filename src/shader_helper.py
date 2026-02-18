import os

def get_source(path, file_name):
    shader_path = os.path.join(path, file_name)

    if not os.path.isfile(shader_path):
        raise FileNotFoundError(f"Shader file not found: {shader_path}")

    with open(shader_path, "r") as f:
        shader_source = f.read()

    if not shader_source.strip():
        raise ValueError(f"Shader file is empty: {shader_path}")

    return shader_source
