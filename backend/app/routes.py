# backend/app/routes.py
from fastapi import APIRouter, Depends, HTTPException
from .schemas import QueryRequest, QueryResponse
from .db import get