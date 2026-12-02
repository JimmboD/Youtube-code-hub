// 1. Inicializamos el mapa vacío de forma segura usando la función nativa m()
global_tnts = m();

__command() -> (
    bloque_mirado = query(player(), 'trace', 100);
    
    if (bloque_mirado == null,
        print(player(), format('r No estás apuntando a ningún bloque válido.'));
        return();
    );
    
    posicion_tnt = pos(bloque_mirado) + [0.5, 1, 0.5];
    nueva_tnt = spawn('tnt', posicion_tnt);
    
    // 2. Usamos put(mapa, clave, valor) para inyectar los datos en memoria
    // Guardamos una lista con dos elementos: la entidad física y el tick de inicio
    put(global_tnts, nueva_tnt ~ 'id', [nueva_tnt, tick_time()]);
    
    print(player(), format('g Cronómetro iniciado...'));
);

__on_tick() -> (
    // Iteramos por las claves que existan en nuestro mapa
    for(keys(global_tnts),
        id = _;
        
        // 3. Usamos get(mapa, clave) para extraer nuestra lista
        datos = get(global_tnts, id);
        
        // Extraemos la entidad (índice 0) y el tiempo inicial (índice 1) de la lista
        entidad = get(datos, 0);
        tiempo_inicio = get(datos, 1);
        
        // Verificamos de forma determinista si el motor ya eliminó a esta entidad
        if (entidad ~ 'removed',
            tiempo_total = tick_time() - tiempo_inicio;
            print(player('all'), str('La TNT tardó %d ticks en explotar.', tiempo_total));
            
            // Limpiamos la memoria para evitar fugas
            delete(global_tnts, id);
        );
    );
);