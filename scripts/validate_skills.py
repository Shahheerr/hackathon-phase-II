#!/usr/bin/env python3
"""
Validation script to verify that generated skills work properly.
This script validates that each skill follows the correct format and has proper structure.
"""

import json
import os
from pathlib import Path
from jsonschema import validate, ValidationError

# Define the schema for a valid skill
SKILL_SCHEMA = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "description": {"type": "string"},
        "input_schema": {"type": "object"},
        "implementation_logic": {"type": "string"},
        "dependencies": {
            "type": "array",
            "items": {"type": "string"}
        },
        "tags": {
            "type": "array",
            "items": {"type": "string"}
        }
    },
    "required": ["name", "description", "input_schema", "implementation_logic"]
}

def validate_skill_format(skill_path):
    """Validate that a skill file follows the correct format."""
    try:
        with open(skill_path, 'r') as f:
            skill_data = json.load(f)

        # Validate against the schema
        validate(instance=skill_data, schema=SKILL_SCHEMA)

        # Check that input_schema itself is a valid JSON schema
        if "input_schema" in skill_data:
            validate(instance=skill_data["input_schema"], schema={
                "type": "object",
                "properties": {
                    "type": {"type": "string", "enum": ["object"]}
                },
                "required": ["type"]
            })

        print(f"✓ {skill_path.name} is valid")
        return True
    except ValidationError as e:
        print(f"✗ {skill_path.name} is invalid: {e.message}")
        return False
    except json.JSONDecodeError as e:
        print(f"✗ {skill_path.name} is not valid JSON: {e}")
        return False
    except Exception as e:
        print(f"✗ {skill_path.name} error: {e}")
        return False

def main():
    """Main validation function."""
    skills_dir = Path('.claude/skills')

    if not skills_dir.exists():
        print(f"Skills directory {skills_dir} does not exist")
        return False

    skill_files = list(skills_dir.glob('*.json'))

    if not skill_files:
        print("No skill files found")
        return False

    print(f"Validating {len(skill_files)} skill files...")

    all_valid = True
    for skill_file in skill_files:
        if not validate_skill_format(skill_file):
            all_valid = False

    if all_valid:
        print("\n✓ All skills are valid!")
        return True
    else:
        print("\n✗ Some skills are invalid!")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)