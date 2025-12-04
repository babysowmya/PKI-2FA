from fastapi import FastAPI
from pydantic import BaseModel
from app.crypto_utils import decrypt_seed
from app.totp_utils import generate_totp, verify_totp

app = FastAPI()

# ==========
# Request Models
# ==========

class EncSeed(BaseModel):
    encrypted_seed: str

class SeedHex(BaseModel):
    seed_hex: str

class VerifyRequest(BaseModel):
    seed_hex: str
    otp: str

# ==========
# API Endpoints
# ==========

# 1️⃣ /decrypt-seed
@app.post("/decrypt-seed")
def api_decrypt(req: EncSeed):
    seed_hex = decrypt_seed(req.encrypted_seed)
    return {"seed_hex": seed_hex}

# 2️⃣ /generate-totp
@app.post("/generate-totp")
def api_generate(req: SeedHex):
    otp = generate_totp(req.seed_hex)
    return {"otp": otp}

# 3️⃣ /verify-totp
@app.post("/verify-totp")
def api_verify(req: VerifyRequest):
    valid = verify_totp(req.seed_hex, req.otp)
    return {"valid": valid}
