from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    preferences: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    preferences: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    is_favorite: Optional[int]=None
    created_at: Optional[Any]=None


class ReadProjects(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    is_favorite: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    due_date: Optional[Any]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    due_date: Optional[Any]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Labels(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[Any]=None


class ReadLabels(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskLabels(BaseModel):
    task_id: int
    label_id: int


class ReadTaskLabels(BaseModel):
    task_id: int
    label_id: int
    class Config:
        from_attributes = True




class PostProjects(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    is_favorite: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    is_favorite: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    preferences: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    preferences: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLabels(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskLabelsTaskId(BaseModel):
    task_id: int = Field(...)
    label_id: int = Field(...)

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    due_date: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    due_date: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskLabels(BaseModel):
    task_id: int = Field(...)
    label_id: int = Field(...)

    class Config:
        from_attributes = True



class PutLabelsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLabelsIdQueryParams(BaseModel):
    """Query parameter validation for delete_labels_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLabelsIdQueryParams(BaseModel):
    """Query parameter validation for get_labels_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskLabelsTaskIdQueryParams(BaseModel):
    """Query parameter validation for get_task_labels_task_id"""
    task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTaskLabelsTaskIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_labels_task_id"""
    task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
