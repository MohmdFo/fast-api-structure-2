from sqlalchemy.orm import Session
from typing import Optional, List
from app.models.tag import Tag
from app.schemas.tag import TagCreate, TagUpdate
from fastapi import HTTPException, status


class TagService:
    """Tag service for business logic."""
    
    def get_tag_by_id(self, db: Session, tag_id: int) -> Optional[Tag]:
        """Get tag by ID."""
        return db.query(Tag).filter(Tag.id == tag_id).first()
    
    def get_tag_by_name(self, db: Session, name: str) -> Optional[Tag]:
        """Get tag by name."""
        return db.query(Tag).filter(Tag.name == name).first()
    
    def get_tags(self, db: Session, skip: int = 0, limit: int = 100) -> List[Tag]:
        """Get list of tags with pagination."""
        return db.query(Tag).offset(skip).limit(limit).all()
    
    def create_tag(self, db: Session, tag: TagCreate) -> Tag:
        """Create a new tag."""
        # Check if tag already exists
        if self.get_tag_by_name(db, tag.name):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Tag with this name already exists"
            )
        
        # Create new tag
        db_tag = Tag(
            name=tag.name,
            description=tag.description,
            color=tag.color
        )
        db.add(db_tag)
        db.commit()
        db.refresh(db_tag)
        return db_tag
    
    def update_tag(self, db: Session, tag_id: int, tag_update: TagUpdate) -> Optional[Tag]:
        """Update tag."""
        db_tag = self.get_tag_by_id(db, tag_id)
        if not db_tag:
            return None
        
        update_data = tag_update.dict(exclude_unset=True)
        
        # Check if new name conflicts with existing tag
        if "name" in update_data and update_data["name"] != db_tag.name:
            if self.get_tag_by_name(db, update_data["name"]):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Tag with this name already exists"
                )
        
        for field, value in update_data.items():
            setattr(db_tag, field, value)
        
        db.commit()
        db.refresh(db_tag)
        return db_tag
    
    def delete_tag(self, db: Session, tag_id: int) -> bool:
        """Delete tag."""
        db_tag = self.get_tag_by_id(db, tag_id)
        if not db_tag:
            return False
        
        db.delete(db_tag)
        db.commit()
        return True
