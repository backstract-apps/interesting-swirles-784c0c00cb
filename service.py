from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    color: str = raw_data.color
    is_favorite: int = raw_data.is_favorite
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "color": color,
        "user_id": user_id,
        "created_at": created_at,
        "is_favorite": is_favorite,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    color: str = raw_data.color
    is_favorite: int = raw_data.is_favorite
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "color": color,
            "user_id": user_id,
            "created_at": created_at,
            "is_favorite": is_favorite,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    preferences: str = raw_data.preferences
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "full_name": full_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "preferences": preferences,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    preferences: str = raw_data.preferences
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "full_name": full_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "preferences": preferences,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_labels(db: Session, raw_data: schemas.PostLabels):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    color: str = raw_data.color
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "color": color,
        "user_id": user_id,
        "created_at": created_at,
    }
    new_labels = models.Labels(**record_to_be_added)
    db.add(new_labels)
    db.commit()
    db.refresh(new_labels)
    labels_inserted_record = new_labels.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"labels_inserted_record": labels_inserted_record},
    }
    return res


async def delete_labels_id(db: Session, id: int):

    query = db.query(models.Labels)
    query = query.filter(and_(models.Labels.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        labels_deleted = record_to_delete.to_dict()
    else:
        labels_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"labels_deleted": labels_deleted},
    }
    return res


async def get_task_labels(db: Session):

    query = db.query(models.TaskLabels)

    task_labels_all = query.all()
    task_labels_all = (
        [new_data.to_dict() for new_data in task_labels_all]
        if task_labels_all
        else task_labels_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_labels_all": task_labels_all},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def put_task_labels_task_id(db: Session, raw_data: schemas.PutTaskLabelsTaskId):
    task_id: int = raw_data.task_id
    label_id: int = raw_data.label_id

    query = db.query(models.TaskLabels)
    query = query.filter(and_(models.TaskLabels.task_id == task_id))
    task_labels_edited_record = query.first()

    if task_labels_edited_record:
        for key, value in {"task_id": task_id, "label_id": label_id}.items():
            setattr(task_labels_edited_record, key, value)

        db.commit()
        db.refresh(task_labels_edited_record)

        task_labels_edited_record = (
            task_labels_edited_record.to_dict()
            if hasattr(task_labels_edited_record, "to_dict")
            else vars(task_labels_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_labels_edited_record": task_labels_edited_record},
    }
    return res


async def get_labels(db: Session):

    query = db.query(models.Labels)

    labels_all = query.all()
    labels_all = (
        [new_data.to_dict() for new_data in labels_all] if labels_all else labels_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"labels_all": labels_all},
    }
    return res


async def get_labels_id(db: Session, id: int):

    query = db.query(models.Labels)
    query = query.filter(and_(models.Labels.id == id))

    labels_one = query.first()

    labels_one = (
        (labels_one.to_dict() if hasattr(labels_one, "to_dict") else vars(labels_one))
        if labels_one
        else labels_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"labels_one": labels_one},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    user_id: int = raw_data.user_id
    project_id: int = raw_data.project_id
    title: str = raw_data.title
    priority: int = raw_data.priority
    due_date: str = convert_to_datetime(raw_data.due_date)
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "due_date": due_date,
        "priority": priority,
        "created_at": created_at,
        "project_id": project_id,
        "is_completed": is_completed,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    project_id: int = raw_data.project_id
    title: str = raw_data.title
    priority: int = raw_data.priority
    due_date: str = convert_to_datetime(raw_data.due_date)
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "due_date": due_date,
            "priority": priority,
            "created_at": created_at,
            "project_id": project_id,
            "is_completed": is_completed,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_task_labels_task_id(db: Session, task_id: int):

    query = db.query(models.TaskLabels)
    query = query.filter(and_(models.TaskLabels.task_id == task_id))

    task_labels_one = query.first()

    task_labels_one = (
        (
            task_labels_one.to_dict()
            if hasattr(task_labels_one, "to_dict")
            else vars(task_labels_one)
        )
        if task_labels_one
        else task_labels_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_labels_one": task_labels_one},
    }
    return res


async def post_task_labels(db: Session, raw_data: schemas.PostTaskLabels):
    task_id: int = raw_data.task_id
    label_id: int = raw_data.label_id

    record_to_be_added = {"task_id": task_id, "label_id": label_id}
    new_task_labels = models.TaskLabels(**record_to_be_added)
    db.add(new_task_labels)
    db.commit()
    db.refresh(new_task_labels)
    task_labels_inserted_record = new_task_labels.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_labels_inserted_record": task_labels_inserted_record},
    }
    return res


async def put_labels_id(db: Session, raw_data: schemas.PutLabelsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    color: str = raw_data.color
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Labels)
    query = query.filter(and_(models.Labels.id == id))
    labels_edited_record = query.first()

    if labels_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "color": color,
            "user_id": user_id,
            "created_at": created_at,
        }.items():
            setattr(labels_edited_record, key, value)

        db.commit()
        db.refresh(labels_edited_record)

        labels_edited_record = (
            labels_edited_record.to_dict()
            if hasattr(labels_edited_record, "to_dict")
            else vars(labels_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"labels_edited_record": labels_edited_record},
    }
    return res


async def delete_task_labels_task_id(db: Session, task_id: int):

    query = db.query(models.TaskLabels)
    query = query.filter(and_(models.TaskLabels.task_id == task_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        task_labels_deleted = record_to_delete.to_dict()
    else:
        task_labels_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_labels_deleted": task_labels_deleted},
    }
    return res
