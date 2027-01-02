
import httpx


class OpenDotaClient:
    def __init__(self):
        self.base_url = "https://api.opendota.com/api"

    async def _get(self, endpoint: str) -> list[dict]:
        url = f"{self.base_url}{endpoint}"
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url)
                response.raise_for_status()
                return response.json()
        except httpx.HTTPStatusError as error:
            print(f"HTTP Error: {error.response.status_code}")
            return []
        except httpx.RequestError:
            print("Request Error")
            return []



    async def get_recent_matches(self, account_id: int) -> list[dict]:
        return await self._get(f"/players/{account_id}/recentMatches")


    async def get_heroes(self) -> list[dict]:
        return await self._get("/heroes")