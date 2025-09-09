from app.database import SessionLocal, Booking, DocumentMetaInfo

db = SessionLocal()

print("Bookings:")
for b in db.query(Booking).all():
    print(f"{b.id}: {b.name}, {b.email}, {b.date}, {b.time}")

print("\n Document Metadata:")
for d in db.query(DocumentMetaInfo).all():
    preview = d.meta_info[:50] if d.meta_info else "[No preview available]"
    print(f"{d.id}: {d.filename}, chunk {d.chunk_id}, preview: {preview}")

db.close()