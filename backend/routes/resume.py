from flask import Blueprint, request, jsonify, Response
from flask_jwt_extended import jwt_required
from models import db, Resume

resume_bp = Blueprint("resume", __name__)

ALLOWED_CONTENT_TYPES = {
    "application/pdf": ".pdf",
}


@resume_bp.route("", methods=["GET"])
def download_resume():
    r = Resume.query.order_by(Resume.id.desc()).first()
    if not r:
        return jsonify({"error": "No resume uploaded yet."}), 404
    return Response(
        r.data,
        mimetype=r.content_type,
        headers={
            "Content-Disposition": f'attachment; filename="{r.filename}"'
        },
    )


@resume_bp.route("/info", methods=["GET"])
def resume_info():
    r = Resume.query.order_by(Resume.id.desc()).first()
    if not r:
        return jsonify(None)
    return jsonify(r.to_dict())


@resume_bp.route("", methods=["POST"])
@jwt_required()
def upload_resume():
    if "file" not in request.files:
        return jsonify({"error": "No file provided."}), 400

    file = request.files["file"]
    if not file.filename:
        return jsonify({"error": "No file selected."}), 400

    content_type = file.mimetype or "application/pdf"
    if content_type not in ALLOWED_CONTENT_TYPES:
        return jsonify({"error": "Only PDF files are allowed."}), 400

    data = file.read()
    if not data:
        return jsonify({"error": "The uploaded file is empty."}), 400

    # Keep a single current resume row (overwrite rather than accumulate).
    r = Resume.query.order_by(Resume.id.desc()).first()
    if not r:
        r = Resume(filename=file.filename, content_type=content_type, data=data)
        db.session.add(r)
    else:
        r.filename = file.filename
        r.content_type = content_type
        r.data = data

    db.session.commit()
    return jsonify(r.to_dict()), 201
