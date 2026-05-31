from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_collections(
    request: Request,
    db: Session,
):

    query = db.query(models.Collections)

    collections_all = query.all()
    collections_all = (
        [new_data.to_dict() for new_data in collections_all]
        if collections_all
        else collections_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collections_all": collections_all},
    }
    return res


async def get_genres(
    request: Request,
    db: Session,
):

    query = db.query(models.Genres)

    genres_all = query.all()
    genres_all = (
        [new_data.to_dict() for new_data in genres_all] if genres_all else genres_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"genres_all": genres_all},
    }
    return res


async def get_movies(
    request: Request,
    db: Session,
):

    query = db.query(models.Movies)

    movies_all = query.all()
    movies_all = (
        [new_data.to_dict() for new_data in movies_all] if movies_all else movies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movies_all": movies_all},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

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


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJ5dXZlZGl0aW5nQGdtYWlsLmNvbSIsICJ1c2VyX2lkIjogIjQzZjQ4MDVmZDUwZDQ4NTFhNjUzYjkwMDA3NjdhY2QxIiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMDEiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogInl1dmVkaXRpbmciLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3ODA3OTkwNzgsICJleHBpcnlfdGltZSI6IDE3ODA3OTkwNzh9QGsTIBjVbR7S4f9GMGQl7kD0ns2LbhDA-IX3IN1FhFdBAT3rJ7Jmk3cvuoXDS8nBoCJct73F710S6XB8VF5ABQ",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_83c508d506f54ff8a2b4a0f2eb06a21a",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_collections_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Collections)
    query = query.filter(and_(models.Collections.id == id))

    collections_one = query.first()

    collections_one = (
        (
            collections_one.to_dict()
            if hasattr(collections_one, "to_dict")
            else vars(collections_one)
        )
        if collections_one
        else collections_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collections_one": collections_one},
    }
    return res


async def post_collections(
    request: Request,
    db: Session,
    raw_data: schemas.PostCollections,
):
    title: str = raw_data.title
    description: str = raw_data.description
    banner_image_url: str = raw_data.banner_image_url
    is_featured: Union[int, float] = raw_data.is_featured
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "title": title,
        "description": description,
        "is_featured": is_featured,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "banner_image_url": banner_image_url,
    }
    new_collections = models.Collections(**record_to_be_added)
    db.add(new_collections)
    db.commit()
    db.refresh(new_collections)
    collections_inserted_record = new_collections.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collections_inserted_record": collections_inserted_record},
    }
    return res


async def put_collections_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCollectionsId,
):
    id: str = raw_data.id
    title: str = raw_data.title
    description: str = raw_data.description
    banner_image_url: str = raw_data.banner_image_url
    is_featured: Union[int, float] = raw_data.is_featured
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Collections)
    query = query.filter(and_(models.Collections.id == id))
    collections_edited_record = query.first()

    if collections_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "description": description,
            "is_featured": is_featured,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "banner_image_url": banner_image_url,
        }.items():
            setattr(collections_edited_record, key, value)

        db.commit()

        db.refresh(collections_edited_record)

        collections_edited_record = (
            collections_edited_record.to_dict()
            if hasattr(collections_edited_record, "to_dict")
            else vars(collections_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collections_edited_record": collections_edited_record},
    }
    return res


async def delete_collections_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Collections)
    query = query.filter(and_(models.Collections.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        collections_deleted = record_to_delete.to_dict()
    else:
        collections_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collections_deleted": collections_deleted},
    }
    return res


async def get_movie_genres(
    request: Request,
    db: Session,
):

    query = db.query(models.MovieGenres)

    movie_genres_all = query.all()
    movie_genres_all = (
        [new_data.to_dict() for new_data in movie_genres_all]
        if movie_genres_all
        else movie_genres_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movie_genres_all": movie_genres_all},
    }
    return res


async def get_movie_genres_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MovieGenres)
    query = query.filter(and_(models.MovieGenres.id == id))

    movie_genres_one = query.first()

    movie_genres_one = (
        (
            movie_genres_one.to_dict()
            if hasattr(movie_genres_one, "to_dict")
            else vars(movie_genres_one)
        )
        if movie_genres_one
        else movie_genres_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movie_genres_one": movie_genres_one},
    }
    return res


async def post_movie_genres(
    request: Request,
    db: Session,
    raw_data: schemas.PostMovieGenres,
):
    movie_id: Union[int, float] = raw_data.movie_id
    genre_id: Union[int, float] = raw_data.genre_id

    record_to_be_added = {"genre_id": genre_id, "movie_id": movie_id}
    new_movie_genres = models.MovieGenres(**record_to_be_added)
    db.add(new_movie_genres)
    db.commit()
    db.refresh(new_movie_genres)
    movie_genres_inserted_record = new_movie_genres.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movie_genres_inserted_record": movie_genres_inserted_record},
    }
    return res


async def put_movie_genres_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMovieGenresId,
):
    id: str = raw_data.id
    movie_id: Union[int, float] = raw_data.movie_id
    genre_id: Union[int, float] = raw_data.genre_id

    query = db.query(models.MovieGenres)
    query = query.filter(and_(models.MovieGenres.id == id))
    movie_genres_edited_record = query.first()

    if movie_genres_edited_record:
        for key, value in {
            "id": id,
            "genre_id": genre_id,
            "movie_id": movie_id,
        }.items():
            setattr(movie_genres_edited_record, key, value)

        db.commit()

        db.refresh(movie_genres_edited_record)

        movie_genres_edited_record = (
            movie_genres_edited_record.to_dict()
            if hasattr(movie_genres_edited_record, "to_dict")
            else vars(movie_genres_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movie_genres_edited_record": movie_genres_edited_record},
    }
    return res


async def delete_movie_genres_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MovieGenres)
    query = query.filter(and_(models.MovieGenres.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        movie_genres_deleted = record_to_delete.to_dict()
    else:
        movie_genres_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movie_genres_deleted": movie_genres_deleted},
    }
    return res


async def get_collection_movies(
    request: Request,
    db: Session,
):

    query = db.query(models.CollectionMovies)

    collection_movies_all = query.all()
    collection_movies_all = (
        [new_data.to_dict() for new_data in collection_movies_all]
        if collection_movies_all
        else collection_movies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collection_movies_all": collection_movies_all},
    }
    return res


async def get_collection_movies_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CollectionMovies)
    query = query.filter(and_(models.CollectionMovies.id == id))

    collection_movies_one = query.first()

    collection_movies_one = (
        (
            collection_movies_one.to_dict()
            if hasattr(collection_movies_one, "to_dict")
            else vars(collection_movies_one)
        )
        if collection_movies_one
        else collection_movies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collection_movies_one": collection_movies_one},
    }
    return res


async def post_collection_movies(
    request: Request,
    db: Session,
    raw_data: schemas.PostCollectionMovies,
):
    collection_id: Union[int, float] = raw_data.collection_id
    movie_id: Union[int, float] = raw_data.movie_id
    sort_order: Union[int, float] = raw_data.sort_order

    record_to_be_added = {
        "movie_id": movie_id,
        "sort_order": sort_order,
        "collection_id": collection_id,
    }
    new_collection_movies = models.CollectionMovies(**record_to_be_added)
    db.add(new_collection_movies)
    db.commit()
    db.refresh(new_collection_movies)
    collection_movies_inserted_record = new_collection_movies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "collection_movies_inserted_record": collection_movies_inserted_record
        },
    }
    return res


async def put_collection_movies_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCollectionMoviesId,
):
    id: str = raw_data.id
    collection_id: Union[int, float] = raw_data.collection_id
    movie_id: Union[int, float] = raw_data.movie_id
    sort_order: Union[int, float] = raw_data.sort_order

    query = db.query(models.CollectionMovies)
    query = query.filter(and_(models.CollectionMovies.id == id))
    collection_movies_edited_record = query.first()

    if collection_movies_edited_record:
        for key, value in {
            "id": id,
            "movie_id": movie_id,
            "sort_order": sort_order,
            "collection_id": collection_id,
        }.items():
            setattr(collection_movies_edited_record, key, value)

        db.commit()

        db.refresh(collection_movies_edited_record)

        collection_movies_edited_record = (
            collection_movies_edited_record.to_dict()
            if hasattr(collection_movies_edited_record, "to_dict")
            else vars(collection_movies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collection_movies_edited_record": collection_movies_edited_record},
    }
    return res


async def delete_collection_movies_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CollectionMovies)
    query = query.filter(and_(models.CollectionMovies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        collection_movies_deleted = record_to_delete.to_dict()
    else:
        collection_movies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collection_movies_deleted": collection_movies_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """RcDdbRyrNowsYFRw_7PCHZhLaxc321EC07IVsw16R-8="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_genres_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Genres)
    query = query.filter(and_(models.Genres.id == id))

    genres_one = query.first()

    genres_one = (
        (genres_one.to_dict() if hasattr(genres_one, "to_dict") else vars(genres_one))
        if genres_one
        else genres_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"genres_one": genres_one},
    }
    return res


async def post_genres(
    request: Request,
    db: Session,
    raw_data: schemas.PostGenres,
):
    name: str = raw_data.name
    slug: str = raw_data.slug
    banner_image_url: str = raw_data.banner_image_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "slug": slug,
        "created_at_dt": created_at_dt,
        "banner_image_url": banner_image_url,
    }
    new_genres = models.Genres(**record_to_be_added)
    db.add(new_genres)
    db.commit()
    db.refresh(new_genres)
    genres_inserted_record = new_genres.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"genres_inserted_record": genres_inserted_record},
    }
    return res


async def put_genres_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutGenresId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    slug: str = raw_data.slug
    banner_image_url: str = raw_data.banner_image_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Genres)
    query = query.filter(and_(models.Genres.id == id))
    genres_edited_record = query.first()

    if genres_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "created_at_dt": created_at_dt,
            "banner_image_url": banner_image_url,
        }.items():
            setattr(genres_edited_record, key, value)

        db.commit()

        db.refresh(genres_edited_record)

        genres_edited_record = (
            genres_edited_record.to_dict()
            if hasattr(genres_edited_record, "to_dict")
            else vars(genres_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"genres_edited_record": genres_edited_record},
    }
    return res


async def delete_genres_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Genres)
    query = query.filter(and_(models.Genres.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        genres_deleted = record_to_delete.to_dict()
    else:
        genres_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"genres_deleted": genres_deleted},
    }
    return res


async def get_movies_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Movies)
    query = query.filter(and_(models.Movies.id == id))

    movies_one = query.first()

    movies_one = (
        (movies_one.to_dict() if hasattr(movies_one, "to_dict") else vars(movies_one))
        if movies_one
        else movies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movies_one": movies_one},
    }
    return res


async def post_movies(
    request: Request,
    db: Session,
    raw_data: schemas.PostMovies,
):
    title: str = raw_data.title
    synopsis: str = raw_data.synopsis
    release_year: Union[int, float] = raw_data.release_year
    runtime_minutes: Union[int, float] = raw_data.runtime_minutes
    language: str = raw_data.language
    poster_url: str = raw_data.poster_url
    backdrop_url: str = raw_data.backdrop_url
    trailer_url: str = raw_data.trailer_url
    critic_score: float = raw_data.critic_score
    audience_score: float = raw_data.audience_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "title": title,
        "language": language,
        "synopsis": synopsis,
        "poster_url": poster_url,
        "trailer_url": trailer_url,
        "backdrop_url": backdrop_url,
        "critic_score": critic_score,
        "release_year": release_year,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "audience_score": audience_score,
        "runtime_minutes": runtime_minutes,
    }
    new_movies = models.Movies(**record_to_be_added)
    db.add(new_movies)
    db.commit()
    db.refresh(new_movies)
    movies_inserted_record = new_movies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movies_inserted_record": movies_inserted_record},
    }
    return res


async def put_movies_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMoviesId,
):
    id: str = raw_data.id
    title: str = raw_data.title
    synopsis: str = raw_data.synopsis
    release_year: Union[int, float] = raw_data.release_year
    runtime_minutes: Union[int, float] = raw_data.runtime_minutes
    language: str = raw_data.language
    poster_url: str = raw_data.poster_url
    backdrop_url: str = raw_data.backdrop_url
    trailer_url: str = raw_data.trailer_url
    critic_score: float = raw_data.critic_score
    audience_score: float = raw_data.audience_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Movies)
    query = query.filter(and_(models.Movies.id == id))
    movies_edited_record = query.first()

    if movies_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "language": language,
            "synopsis": synopsis,
            "poster_url": poster_url,
            "trailer_url": trailer_url,
            "backdrop_url": backdrop_url,
            "critic_score": critic_score,
            "release_year": release_year,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "audience_score": audience_score,
            "runtime_minutes": runtime_minutes,
        }.items():
            setattr(movies_edited_record, key, value)

        db.commit()

        db.refresh(movies_edited_record)

        movies_edited_record = (
            movies_edited_record.to_dict()
            if hasattr(movies_edited_record, "to_dict")
            else vars(movies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movies_edited_record": movies_edited_record},
    }
    return res


async def delete_movies_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Movies)
    query = query.filter(and_(models.Movies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        movies_deleted = record_to_delete.to_dict()
    else:
        movies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movies_deleted": movies_deleted},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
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


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """RcDdbRyrNowsYFRw_7PCHZhLaxc321EC07IVsw16R-8="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """RcDdbRyrNowsYFRw_7PCHZhLaxc321EC07IVsw16R-8=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
