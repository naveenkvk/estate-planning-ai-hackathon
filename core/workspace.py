import asyncio
from typing import Dict, Any

class SharedWorkspace:
    def __init__(self):
        self._data: Dict[str, Dict[str, Any]] = {}
        self._locks: Dict[str, asyncio.Lock] = {}

    def _get_lock(self, wsid: str):
        if wsid not in self._locks:
            self._locks[wsid] = asyncio.Lock()
        return self._locks[wsid]

    async def update(self, wsid: str, namespace: str, payload: Any):
        async with self._get_lock(wsid):
            self._data.setdefault(wsid, {})[namespace] = payload
            return self._data[wsid]

    async def read(self, wsid: str):
        async with self._get_lock(wsid):
            return self._data.get(wsid, {})

    async def reset(self, wsid: str):
        async with self._get_lock(wsid):
            self._data[wsid] = {}
            return {}
