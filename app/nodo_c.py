import asyncio
import websockets

# 1. CLIENTE: Cierra el anillo enviando de vuelta al Nodo A
async def forward_to_node_a(mensaje):
    async with websockets.connect("ws://localhost:3000") as websocket:
        await websocket.send(mensaje)

# 2. SERVIDOR: Escucha al Nodo B en el puerto 3000
async def handler(websocket):
    async for message in websocket:
        print(f"[Nodo C] Recibí: '{message}'. Devolviendo al Nodo A...")
        
        # Pasa el texto exactamente como llegó
        await forward_to_node_a(message)

async def main():
    print("[Nodo C] Iniciado en puerto 3000...")
    async with websockets.serve(handler, "0.0.0.0", 3004):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())