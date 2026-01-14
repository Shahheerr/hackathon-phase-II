# API Contract: phase-2-refinement-and-system-stability

## Overview
This document defines the API contracts that are affected by the refinement and system stability work.

## Authentication Endpoints

### POST /api/v1/auth/signup
**Purpose**: Register a new user
**Request**:
- Content-Type: application/json
- Body: { "email": "user@example.com", "name": "User Name", "password": "securePassword" }

**Response**:
- 200: { "success": true, "data": { "user": { "id": "uuid", "email": "user@example.com", "name": "User Name" } }, "message": "User created successfully" }
- 400: Validation error
- 409: User already exists

### POST /api/v1/auth/login
**Purpose**: Authenticate a user
**Request**:
- Content-Type: application/json
- Body: { "email": "user@example.com", "password": "securePassword" }

**Response**:
- 200: { "success": true, "data": { "user": { "id": "uuid", "email": "user@example.com", "name": "User Name" }, "token": "jwt_token" }, "message": "Login successful" }
- 400: Invalid credentials

## Task Management Endpoints

### GET /api/v1/tasks
**Purpose**: Retrieve all tasks for the authenticated user
**Headers**:
- Authorization: Bearer {jwt_token}

**Response**:
- 200: { "success": true, "data": { "tasks": [...], "total": 5, "limit": 20, "offset": 0 }, "message": "Tasks retrieved successfully" }
- 401: Unauthorized

### POST /api/v1/tasks
**Purpose**: Create a new task for the authenticated user
**Headers**:
- Authorization: Bearer {jwt_token}
**Request Body**:
- { "title": "Task Title", "description": "Task Description", "completed": false }

**Response**:
- 201: { "success": true, "data": { "id": "uuid", "user_id": "user_uuid", "title": "Task Title", ... }, "message": "Task created successfully" }
- 400: Validation error
- 401: Unauthorized

### GET /api/v1/tasks/{id}
**Purpose**: Retrieve a specific task for the authenticated user
**Headers**:
- Authorization: Bearer {jwt_token}
**Path Parameter**:
- id: task UUID

**Response**:
- 200: { "success": true, "data": { ...task_data }, "message": "Task retrieved successfully" }
- 401: Unauthorized
- 404: Task not found or not owned by user

### PATCH /api/v1/tasks/{id}
**Purpose**: Update a specific task for the authenticated user
**Headers**:
- Authorization: Bearer {jwt_token}
**Path Parameter**:
- id: task UUID
**Request Body**:
- { "title": "Updated Title", "description": "Updated Description", "completed": true }

**Response**:
- 200: { "success": true, "data": { ...updated_task_data }, "message": "Task updated successfully" }
- 400: Validation error
- 401: Unauthorized
- 404: Task not found or not owned by user

### DELETE /api/v1/tasks/{id}
**Purpose**: Delete a specific task for the authenticated user
**Headers**:
- Authorization: Bearer {jwt_token}
**Path Parameter**:
- id: task UUID

**Response**:
- 200: { "success": true, "data": { "deleted_id": "uuid" }, "message": "Task deleted successfully" }
- 401: Unauthorized
- 404: Task not found or not owned by user

## Health Check Endpoint

### GET /api/v1/health
**Purpose**: Check the health of the API
**Response**:
- 200: { "status": "healthy", "timestamp": "2026-01-06T01:47:00Z" }