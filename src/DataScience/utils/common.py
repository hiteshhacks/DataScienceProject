import os
import yaml
from src.DataScience import logger
import json
import joblib
from ensure import ensure_annotations
from box import ConfigBox
from pathlib import Path
from typing import Any
from box.exceptions import BoxValueError

@ensure_annotations
def read_yaml(path_to_yaml: Path) -> ConfigBox:
    """
    Reads a yaml file and returns a ConfigBox object.

    Args:
        path_to_yaml (Path): Path to the yaml file.
        """
    try:
        with open(path_to_yaml)as yaml_file:
            content = yaml.safe_load(yaml_file)
            logger.info(f"yaml file: {path_to_yaml} loaded successfully")
            return ConfigBox(content)
    except BoxValueError :
        raise BoxValueError("yaml file is empty")
    except Exception as e:
        raise e



@ensure_annotations
def create_directories(path_to_directories: list , verbose=True):
    """
    Creates a list of directories.

    Args:
        path_to_directories (list[Path]): List of directories to be created.
    """
    for path in path_to_directories:
        os.makedirs(path, exist_ok=True)
        logger.info(f"Directory: {path} created successfully")


@ensure_annotations
def save_json(path: Path, data: dict):
    """
    Saves a dictionary to a json file.

    Args:
        path (Path): Path to the json file.
        data (dict): Dictionary to be saved.
    """
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

    logger.info(f"json file: {path} saved successfully")


@ensure_annotations
def load_json(path:Path)-> ConfigBox:
    """
    Loads a json file and returns a ConfigBox object.

    Args:
        path (Path): Path to the json file.
    """

    with open(path) as f:
        content = json.load(f)

    logger.info(f"json file: {path} loaded successfully from {path}")
    return ConfigBox(content)


## to save and load the model

@ensure_annotations
def save_bin(data: Any, path: Path):
    """
    Saves a binary file.

    Args:
        data (Any): Data to be saved.
        path (Path): Path to the binary file.
    """
    joblib.dump(value=data, filename=path)
    logger.info(f"binary file: {path} saved successfully")


@ensure_annotations
def load_bin(path:Path)-> Any:
    """
    Loads a binary file.

    Args:
        path (Path): Path to the binary file.
    """
    data = joblib.load(path)
    logger.info(f"binary file: {path} loaded successfully")
    return data

