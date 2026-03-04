# app/repositories/base.py
from typing import Generic, TypeVar, Type, Optional, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from sqlalchemy.sql import func
from app.db.base import base

ModelType = TypeVar("ModelType", bound=base)

class BaseRepository(Generic[ModelType]):
    """Repository de base avec opérations CRUD génériques"""
    
    def __init__(self, model: Type[ModelType], db: AsyncSession):
        self.model = model
        self.db = db
    
    async def get(self, id: int) -> Optional[ModelType]:
        """Récupère une entité par son ID"""
        return await self.db.get(self.model, id)
    
    async def get_all(
        self, 
        skip: int = 0, 
        limit: int = 100,
        order_by: Optional[str] = None,
        **filters
    ) -> List[ModelType]:
        """Récupère toutes les entités avec filtres optionnels"""
        query = select(self.model)
        
        # Application des filtres
        for key, value in filters.items():
            if hasattr(self.model, key) and value is not None:
                query = query.where(getattr(self.model, key) == value)
        
        # Tri
        if order_by:
            if order_by.startswith("-"):
                query = query.order_by(getattr(self.model, order_by[1:]).desc())
            else:
                query = query.order_by(getattr(self.model, order_by))
        
        query = query.offset(skip).limit(limit)
        result = await self.db.execute(query)
        return result.scalars().all()
    
    async def create(self, **kwargs) -> ModelType:
        """Crée une nouvelle entité"""
        instance = self.model(**kwargs)
        self.db.add(instance)
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(instance)
        return instance
    
    async def update(self, id: int, **kwargs) -> Optional[ModelType]:
        """Met à jour une entité"""
        # Récupérer l'instance
        instance = await self.get(id)
        if not instance:
            return None
        
        # Mise à jour des champs
        for key, value in kwargs.items():
            if hasattr(instance, key) and value is not None:
                setattr(instance, key, value)
        
        # Mise à jour automatique du champ updated_at si présent
        if hasattr(instance, 'updated_at'):
            instance.updated_at = func.now()
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(instance)
        return instance
    
    async def delete(self, id: int) -> bool:
        """Supprime une entité"""
        instance = await self.get(id)
        if not instance:
            return False
        
        await self.db.delete(instance)
        await self.db.commit()
        await self.db.flush()
        return True
    
    async def count(self, **filters) -> int:
        """Compte le nombre d'entités avec filtres"""
        query = select(func.count()).select_from(self.model)
        
        for key, value in filters.items():
            if hasattr(self.model, key) and value is not None:
                query = query.where(getattr(self.model, key) == value)
        
        result = await self.db.execute(query)
        return result.scalar()