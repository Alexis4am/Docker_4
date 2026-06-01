import asyncio
import websockets

# 1. CLIENTE: Envía hacia el Nodo B
async def forward_to_node_b(mensaje):
    #nodo b
    async with websockets.connect("ws://localhost:3002") as websocket:
        await websocket.send(mensaje)
        print(f"[Nodo A] -> Enviado a B: '{mensaje}'")

# 2. SERVIDOR: Escucha en el puerto 
async def handler(websocket):
    async for message in websocket:
        
        # Si el mensaje que llega es exactamente el saludo, significa que dio toda la vuelta
        if message == "hola profesor":
            print(f"CICLO COMPLETADO. Mensaje final recibido: '{message}'")
            
        # Si es cualquier otra cosa (como tu disparo manual), iniciamos el anillo
        else:
            print(f"\n[Nodo A] Disparo manual recibido. Iniciando anillo...")
            await forward_to_node_b("hola profesor")

async def main():
    print("[Nodo A] Iniciado en puerto 3000...")
    async with websockets.serve(handler, "0.0.0.0", 3000):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())