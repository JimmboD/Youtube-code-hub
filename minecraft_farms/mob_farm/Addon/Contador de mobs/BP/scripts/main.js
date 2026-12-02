import { world, system } from "@minecraft/server";

// Escuchamos el evento de spawn después de que ocurra
world.afterEvents.entitySpawn.subscribe((eventData) => {
    const entity = eventData.entity;

    // Obtenemos coordenadas redondeadas para tu matriz 3D
    const { x, y, z } = entity.location;
    const posX = Math.floor(x);
    const posY = Math.floor(y);
    const posZ = Math.floor(z);

    // Filtramos para no contar proyectiles o items, solo mobs
    if (entity.typeId.includes(':')) {
        const timestamp = system.currentTick;

        // Armamos la cadena de texto con los datos
        const mensaje = `DATA_POINT|${timestamp}|${entity.typeId}|${posX}|${posY}|${posZ}`;

        // Esta es la linea magica que lo manda al chat del juego
        world.sendMessage(mensaje);
    }
});