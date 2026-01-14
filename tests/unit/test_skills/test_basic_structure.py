import pytest
import json
from pathlib import Path

def test_skill_files_exist():
    """Test that all skill files exist"""
    skills_dir = Path('.claude/skills')
    assert skills_dir.exists(), "Skills directory should exist"

    expected_skills = [
        'generate_fastapi_route.json',
        'generate_nextjs_page.json',
        'setup_neon_connection.json',
        'apply_better_auth_middleware.json'
    ]

    for skill_name in expected_skills:
        skill_path = skills_dir / skill_name
        assert skill_path.exists(), f"Skill file {skill_name} should exist"

def test_skill_file_structure():
    """Test that skill files have the correct structure"""
    skills_dir = Path('.claude/skills')

    for skill_file in skills_dir.glob('*.json'):
        with open(skill_file, 'r') as f:
            skill_data = json.load(f)

        # Check required fields exist
        assert 'name' in skill_data, f"{skill_file.name} must have 'name' field"
        assert 'description' in skill_data, f"{skill_file.name} must have 'description' field"
        assert 'input_schema' in skill_data, f"{skill_file.name} must have 'input_schema' field"
        assert 'implementation_logic' in skill_data, f"{skill_file.name} must have 'implementation_logic' field"

        # Check that input_schema is a valid object
        assert isinstance(skill_data['input_schema'], dict), f"{skill_file.name} input_schema must be an object"

if __name__ == "__main__":
    test_skill_files_exist()
    test_skill_file_structure()
    print("All tests passed!")