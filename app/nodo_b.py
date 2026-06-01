import asyncio
import websockets

# 1. CLIENTE: Envía hacia el Nodo C
async def forward_to_node_c(mensaje):
    async with websockets.connect("ws://localhost:3004") as websocket:
        await websocket.send(mensaje)


async def handler(websocket):
    async for message in websocket:
        print(f"[Nodo B] Recibí: '{message}'. Reenviando al Nodo C...")
        
        # Pasa el texto exactamente como llegó
        await forward_to_node_c(message)

async def main():
    print("[Nodo B] Iniciado en puerto 3002...")
    async with websockets.serve(handler, "0.0.0.0", 3002):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())