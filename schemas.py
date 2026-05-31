from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class CollectionMovies(BaseModel):
    collection_id: int
    movie_id: int
    sort_order: Optional[Union[int, float]]=None


class ReadCollectionMovies(BaseModel):
    collection_id: int
    movie_id: int
    sort_order: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Collections(BaseModel):
    title: str
    description: Optional[str]=None
    banner_image_url: Optional[str]=None
    is_featured: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCollections(BaseModel):
    title: str
    description: Optional[str]=None
    banner_image_url: Optional[str]=None
    is_featured: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Genres(BaseModel):
    name: str
    slug: str
    banner_image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGenres(BaseModel):
    name: str
    slug: str
    banner_image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MovieGenres(BaseModel):
    movie_id: int
    genre_id: int


class ReadMovieGenres(BaseModel):
    movie_id: int
    genre_id: int
    class Config:
        from_attributes = True


class Movies(BaseModel):
    title: str
    synopsis: Optional[str]=None
    release_year: Optional[Union[int, float]]=None
    runtime_minutes: Optional[Union[int, float]]=None
    language: Optional[str]=None
    poster_url: Optional[str]=None
    backdrop_url: Optional[str]=None
    trailer_url: Optional[str]=None
    critic_score: Optional[float]=None
    audience_score: Optional[float]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadMovies(BaseModel):
    title: str
    synopsis: Optional[str]=None
    release_year: Optional[Union[int, float]]=None
    runtime_minutes: Optional[Union[int, float]]=None
    language: Optional[str]=None
    poster_url: Optional[str]=None
    backdrop_url: Optional[str]=None
    trailer_url: Optional[str]=None
    critic_score: Optional[float]=None
    audience_score: Optional[float]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCollections(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    banner_image_url: Optional[str]=None
    is_featured: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCollectionsId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    banner_image_url: Optional[str]=None
    is_featured: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMovieGenres(BaseModel):
    movie_id: Union[int, float] = Field(...)
    genre_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutMovieGenresId(BaseModel):
    id: str = Field(..., max_length=100)
    movie_id: Union[int, float] = Field(...)
    genre_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostCollectionMovies(BaseModel):
    collection_id: Union[int, float] = Field(...)
    movie_id: Union[int, float] = Field(...)
    sort_order: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutCollectionMoviesId(BaseModel):
    id: str = Field(..., max_length=100)
    collection_id: Union[int, float] = Field(...)
    movie_id: Union[int, float] = Field(...)
    sort_order: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostGenres(BaseModel):
    name: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    banner_image_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGenresId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    banner_image_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMovies(BaseModel):
    title: str = Field(..., max_length=255)
    synopsis: Optional[str]=None
    release_year: Optional[Union[int, float]]=None
    runtime_minutes: Optional[Union[int, float]]=None
    language: Optional[str]=None
    poster_url: Optional[str]=None
    backdrop_url: Optional[str]=None
    trailer_url: Optional[str]=None
    critic_score: Optional[Any]=None
    audience_score: Optional[Any]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMoviesId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    synopsis: Optional[str]=None
    release_year: Optional[Union[int, float]]=None
    runtime_minutes: Optional[Union[int, float]]=None
    language: Optional[str]=None
    poster_url: Optional[str]=None
    backdrop_url: Optional[str]=None
    trailer_url: Optional[str]=None
    critic_score: Optional[Any]=None
    audience_score: Optional[Any]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCollectionsIdQueryParams(BaseModel):
    """Query parameter validation for get_collections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCollectionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_collections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMovieGenresIdQueryParams(BaseModel):
    """Query parameter validation for get_movie_genres_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMovieGenresIdQueryParams(BaseModel):
    """Query parameter validation for delete_movie_genres_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCollectionMoviesIdQueryParams(BaseModel):
    """Query parameter validation for get_collection_movies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCollectionMoviesIdQueryParams(BaseModel):
    """Query parameter validation for delete_collection_movies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGenresIdQueryParams(BaseModel):
    """Query parameter validation for get_genres_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGenresIdQueryParams(BaseModel):
    """Query parameter validation for delete_genres_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMoviesIdQueryParams(BaseModel):
    """Query parameter validation for get_movies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMoviesIdQueryParams(BaseModel):
    """Query parameter validation for delete_movies_id"""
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
