from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from typing import Optional
import json
import asyncio
import sys
from fast_linkedin_scraper import LinkedInSession

# Fix pour Windows asyncio
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

app = FastAPI(
    title="LinkedIn Scraper API",
    description="API pour extraire des profils LinkedIn",
    version="1.0.0"
)

class ProfileRequest(BaseModel):
    profile_url: HttpUrl
    li_at_cookie: str
    headless: bool = True
    wait_time: int = 5000

class ProfileResponse(BaseModel):
    profile_data: dict

@app.get("/")
async def root():
    return {"message": "LinkedIn Scraper API"}

@app.post("/scrape-profile", response_model=ProfileResponse)
async def scrape_profile(request: ProfileRequest):
    try:
        # Configuration pour éviter les erreurs Windows
        session = LinkedInSession.from_cookie(
            request.li_at_cookie,
            headless=request.headless
        )
        async with session as linkedin_session:
            person = await linkedin_session.get_profile(str(request.profile_url))
            
            # Debug: afficher les erreurs de scraping
            profile_data = person.model_dump()
            # Debug logs (can be disabled in production)
            print(f"=== DEBUG SCRAPING ===")
            print(f"URL scrapée: {request.profile_url}")
            print(f"Nom trouvé: {profile_data.get('name', 'Non trouvé')}")
            print(f"Titre trouvé: {profile_data.get('headline', 'Non trouvé')}")
            
            if profile_data.get('scraping_errors'):
                print(f"Erreurs de scraping: {profile_data['scraping_errors']}")
            else:
                print("Aucune erreur de scraping reportée")
            
            # Check empty sections
            empty_sections = [key for key, value in profile_data.items() 
                            if isinstance(value, list) and len(value) == 0]
            
            if empty_sections:
                print(f"Sections vides: {empty_sections}")
            
            # Analyze potential issues
            if not profile_data.get('experiences') and not profile_data.get('educations'):
                print("⚠️  Aucune expérience ni éducation trouvée - causes possibles:")
                print("   1. Cookie li_at expiré ou invalide")
                print("   2. Profil en mode privé/restreint")
                print("   3. LinkedIn a détecté l'automatisation")
                print("   4. Délai de chargement insuffisant")
            
            print(f"=== FIN DEBUG ===\n")
            
            return ProfileResponse(profile_data=profile_data)
    except NotImplementedError as e:
        raise HTTPException(status_code=500, detail="Erreur Playwright sur Windows. Essayez avec WSL ou Linux.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors du scraping: {str(e)}")

@app.post("/test-cookie")
async def test_cookie(cookie_data: dict):
    """Test la validité du cookie LinkedIn"""
    try:
        session = LinkedInSession.from_cookie(cookie_data["li_at_cookie"])
        async with session as linkedin_session:
            # Tester avec votre propre profil pour vérifier l'accès
            profile_url = "https://www.linkedin.com/in/me/"
            try:
                person = await linkedin_session.get_profile(profile_url)
                return {"status": "valid", "name": person.name if hasattr(person, 'name') else "Non trouvé"}
            except Exception as e:
                return {"status": "error", "detail": str(e)}
    except Exception as e:
        return {"status": "invalid", "detail": str(e)}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8100)