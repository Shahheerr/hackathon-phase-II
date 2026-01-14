# Contract: generate_fastapi_route

## Overview
The `generate_fastapi_route` skill automates the creation of FastAPI CRUD endpoints using SQLModel.

## Interface Definition

### Input Schema
```json
{
  "type": "object",
  "properties": {
    "model_name": {
      "type": "string",
      "description": "Name of the SQLModel class to generate routes for"
    },
    "operations": {
      "type": "array",
      "items": {
        "type": "string",
        "enum": ["create", "read", "update", "delete"]
      },
      "description": "List of CRUD operations to generate"
    },
    "model_fields": {
      "type": "object",
      "description": "Schema defining the model fields"
    }
  },
  "required": ["model_name", "operations"],
  "additionalProperties": false
}
```

### Output Schema
```json
{
  "type": "object",
  "properties": {
    "file_path": {
      "type": "string",
      "description": "Path where the generated route file was saved"
    },
    "operations_generated": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "List of operations that were generated"
    },
    "dependencies_added": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "List of dependencies that were added to the project"
    }
  },
  "required": ["file_path", "operations_generated"],
  "additionalProperties": false
}
```

## Expected Behavior
- Generates FastAPI route files with proper CRUD operations based on the SQLModel
- Creates proper request/response models using Pydantic
- Includes database session management
- Adds proper error handling
- Generates OpenAPI documentation

## Validation Criteria
- Generated code must be syntactically correct Python
- Generated endpoints must be importable in FastAPI
- Generated code must follow FastAPI and SQLModel best practices
- Generated endpoints must pass basic validation tests