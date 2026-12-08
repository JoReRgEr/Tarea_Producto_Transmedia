/* ==========================================================================
   WARHAMMER 40.000 · BASE DE DATOS DE PRECIOS
   --------------------------------------------------------------------------
   Fuente: scraping propio de tiendas minoristas (04-12-2026) + dato oficial
   de Games Workshop / Warhammer.com.

   - Goblin Trader ....... 48 productos de 40k (precio actual y PVP)
   - Atlántica Juegos .... 12 productos (Age of Sigmar / Blood Bowl / preventas)
   - Otra Partida 10 ..... 30 productos (pinturas, pinceles, barnices)
   - Kingdom Wargames .... 0 productos (conexión rechazada)

   Los precios son de minorista y pueden variar. El único dato canónico
   sigue siendo el oficial: Set de Iniciación 61,50 € · Combat Patrol $177.
   ========================================================================== */

window.WH40K = {
  actualizado: '04-12-2026',

  tiendas: [
    { id: 'goblintrader', nombre: 'Goblin Trader', url: 'https://www.goblintrader.es',
      productos: 48, estado: 'ok', nota: '48 productos de Warhammer 40.000 con precio y descuento.' },
    { id: 'atlantica', nombre: 'Atlántica Juegos', url: 'https://www.atlanticajuegos.com',
      productos: 12, estado: 'ok', nota: '12 productos, sobre todo Age of Sigmar y Blood Bowl en preventa.' },
    { id: 'otrapartida', nombre: 'Otra Partida 10', url: 'https://otrapartida10.es',
      productos: 30, estado: 'ok', nota: '30 productos: pinturas, pinceles y barnices.' },
    { id: 'kingdom', nombre: 'Kingdom Wargames', url: 'https://www.kingdomwargames.es',
      productos: 0, estado: 'error', nota: 'Conexión rechazada por el servidor: 0 productos recogidos.' }
  ],

  productos: [
    { id: 'gw-set', nombre: 'Set de Iniciación', faccion: 'Neutral', tipo: 'caja',
      precio: 61.50, pvp: null, tienda: 'Games Workshop', estado: 'Oficial',
      nota: 'Dato canónico oficial. Coste de entrada más bajo.' },

    { id: 'gt-01', nombre: 'Space Marines Battleforce: Contingente Indomitus', faccion: 'Space Marines', tipo: 'caja',
      precio: 175.10, pvp: 206.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-02', nombre: 'Space Wolves Battleforce: Champions Of Fenris', faccion: 'Space Marines', tipo: 'caja',
      precio: 175.10, pvp: 206.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-03', nombre: 'Blood Angels Battleforce: Fuerza De Asalto Angelus', faccion: 'Space Marines', tipo: 'caja',
      precio: 136.00, pvp: 160.00, tienda: 'Goblin Trader', estado: 'Agotado' },
    { id: 'gt-04', nombre: 'Necrons Battleforce: Discípulos Del Nekrosor', faccion: 'Necrons', tipo: 'caja',
      precio: 175.10, pvp: 206.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-05', nombre: 'Orks Battleforce: Peñaveloz Akorazada', faccion: 'Orks', tipo: 'caja',
      precio: 175.10, pvp: 206.00, tienda: 'Goblin Trader', estado: 'Disponible' },

    { id: 'gt-06', nombre: 'Warhammer 40,000: Dawn of War IV Desk Mat', faccion: 'Neutral', tipo: 'accesorio',
      precio: 24.00, pvp: null, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-07', nombre: 'Battlefields: Armageddon (Prepintado)', faccion: 'Neutral', tipo: 'tematica',
      precio: 272.00, pvp: 320.00, tienda: 'Goblin Trader', estado: 'Disponible',
      nota: 'Entrega en 3 meses.' },

    { id: 'gt-08', nombre: 'Custodes: Sodalidad De Exterminadores Aquilon', faccion: 'Custodes', tipo: 'escuadra',
      precio: 54.40, pvp: 64.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-09', nombre: 'Custodes: Transporte Gravitatorio Coronus', faccion: 'Custodes', tipo: 'vehiculo',
      precio: 89.25, pvp: 105.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-10', nombre: 'Custodes: Tanque Gravitatorio Caladius Aniquilador', faccion: 'Custodes', tipo: 'vehiculo',
      precio: 68.00, pvp: 80.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-11', nombre: 'Custodes: Tanque Gravitatorio Caladius', faccion: 'Custodes', tipo: 'vehiculo',
      precio: 68.00, pvp: 80.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-12', nombre: 'Custodes: Dreadnought Custodio', faccion: 'Custodes', tipo: 'dreadnought',
      precio: 54.40, pvp: 64.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-13', nombre: 'Custodes: Sodalidad De Guardias Centinelas', faccion: 'Custodes', tipo: 'escuadra',
      precio: 51.00, pvp: 60.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-14', nombre: 'Custodes: Capitán Escudo', faccion: 'Custodes', tipo: 'personaje',
      precio: 30.60, pvp: 36.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-15', nombre: 'Custodes: Sodalidad De Venatari', faccion: 'Custodes', tipo: 'escuadra',
      precio: 56.10, pvp: 66.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-16', nombre: 'Custodes: Sodalidad De Guardias Custodios', faccion: 'Custodes', tipo: 'escuadra',
      precio: 51.00, pvp: 60.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-17', nombre: 'Custodes: Sodalidad De Motos A Reacción Girohalcón', faccion: 'Custodes', tipo: 'vehiculo',
      precio: 54.40, pvp: 64.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-18', nombre: 'Custodes: Dreadnought Pesado Telemon', faccion: 'Custodes', tipo: 'dreadnought',
      precio: 76.50, pvp: 90.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-19', nombre: 'Custodes: Asaltante Gravitatorio Palas', faccion: 'Custodes', tipo: 'vehiculo',
      precio: 54.40, pvp: 64.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-20', nombre: 'Patrulla: Adeptus Custodes', faccion: 'Custodes', tipo: 'patrulla',
      precio: 118.15, pvp: 139.00, tienda: 'Goblin Trader', estado: 'Disponible',
      nota: 'Caja Combat Patrol de los Custodes.' },

    { id: 'gt-21', nombre: 'Journal Tactica: Signus Cluster', faccion: 'Neutral', tipo: 'libro',
      precio: 21.40, pvp: 22.50, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-22', nombre: 'Pack De Mando: Adeptus Custodes (Castellano)', faccion: 'Custodes', tipo: 'escuadra',
      precio: 29.00, pvp: null, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-23', nombre: 'Codex: Adeptus Custodes (Inglés)', faccion: 'Custodes', tipo: 'libro',
      precio: 32.50, pvp: null, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-24', nombre: 'Codex: Adeptus Custodes (Castellano)', faccion: 'Custodes', tipo: 'libro',
      precio: 32.50, pvp: null, tienda: 'Goblin Trader', estado: 'Disponible' },

    { id: 'gt-25', nombre: 'Space Marines: Campeones de Armageddon', faccion: 'Space Marines', tipo: 'escuadra',
      precio: 90.00, pvp: null, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-26', nombre: 'Space Marines: Escuadra De Intercesores', faccion: 'Space Marines', tipo: 'escuadra',
      precio: 45.05, pvp: 53.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-27', nombre: 'Space Marines: Capitán En Moto', faccion: 'Space Marines', tipo: 'personaje',
      precio: 40.40, pvp: 47.50, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-28', nombre: 'Space Marines: Escuadra De Batidores', faccion: 'Space Marines', tipo: 'escuadra',
      precio: 45.90, pvp: 54.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-29', nombre: 'Warhammer 40000: Space Marines Dice (2026)', faccion: 'Space Marines', tipo: 'dados',
      precio: 26.00, pvp: null, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-30', nombre: 'Space Marines: Erradicadores Con Bólteres Pesados', faccion: 'Space Marines', tipo: 'escuadra',
      precio: 43.35, pvp: 51.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-31', nombre: 'Space Marines: Rhino', faccion: 'Space Marines', tipo: 'vehiculo',
      precio: 42.50, pvp: 50.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-32', nombre: 'Space Marines: Land Speeder', faccion: 'Space Marines', tipo: 'vehiculo',
      precio: 44.20, pvp: 52.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-33', nombre: 'Space Marines: Escuadra De Veteranos De Vanguardia', faccion: 'Space Marines', tipo: 'escuadra',
      precio: 45.05, pvp: 53.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-34', nombre: 'Pack De Mando: Space Marines (Castellano)', faccion: 'Space Marines', tipo: 'escuadra',
      precio: 24.65, pvp: 29.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-35', nombre: 'Codex: Space Marines (Inglés)', faccion: 'Space Marines', tipo: 'libro',
      precio: 32.50, pvp: null, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-36', nombre: 'Codex: Space Marines (Castellano)', faccion: 'Space Marines', tipo: 'libro',
      precio: 32.50, pvp: null, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-37', nombre: 'Space Marines: Kaius Konorius', faccion: 'Space Marines', tipo: 'personaje',
      precio: 32.75, pvp: 38.50, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-38', nombre: 'Kuadrilla de Mando de Armageddon', faccion: 'Space Marines', tipo: 'escuadra',
      precio: 80.00, pvp: null, tienda: 'Goblin Trader', estado: 'Disponible' },

    { id: 'gt-39', nombre: 'Orks: Kaudillo', faccion: 'Orks', tipo: 'personaje',
      precio: 31.45, pvp: 37.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-40', nombre: 'Orks: Nazdreg', faccion: 'Orks', tipo: 'personaje',
      precio: 40.40, pvp: 47.50, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-41', nombre: 'Orks: Mechadakka De Mekániko', faccion: 'Orks', tipo: 'personaje',
      precio: 54.40, pvp: 64.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-42', nombre: 'Orks: Chikoz', faccion: 'Orks', tipo: 'escuadra',
      precio: 44.20, pvp: 52.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-43', nombre: 'Orks: Peña De Moteroz', faccion: 'Orks', tipo: 'escuadra',
      precio: 46.75, pvp: 55.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-44', nombre: 'Orks: Kamión', faccion: 'Orks', tipo: 'vehiculo',
      precio: 56.95, pvp: 67.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-45', nombre: 'Orks: Chapuzaz', faccion: 'Orks', tipo: 'personaje',
      precio: 29.35, pvp: 34.50, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-46', nombre: 'Orks: Mototanke', faccion: 'Orks', tipo: 'vehiculo',
      precio: 45.05, pvp: 53.00, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-47', nombre: 'Orks: Eztrambótiko', faccion: 'Orks', tipo: 'personaje',
      precio: 29.35, pvp: 34.50, tienda: 'Goblin Trader', estado: 'Disponible' },
    { id: 'gt-48', nombre: 'Codex: Orks (Inglés)', faccion: 'Orks', tipo: 'libro',
      precio: 32.50, pvp: null, tienda: 'Goblin Trader', estado: 'Disponible' }
  ],

  accesorios: [
    { id: 'ac-01', nombre: 'Dry Brush Set Pelo Natural (S, M y L)', precio: 26.90, tipo: 'Pincel' },
    { id: 'ac-02', nombre: 'Detail Design Set Pincel Sintético (0, 1 y 2)', precio: 11.15, tipo: 'Pincel' },
    { id: 'ac-03', nombre: 'Detail Definition Set Pincel Sintético (4/0, 3/0 y 2/0)', precio: 11.15, tipo: 'Pincel' },
    { id: 'ac-04', nombre: 'Detail Pincel Redondo Sintético No. 4/0', precio: 3.90, tipo: 'Pincel' },
    { id: 'ac-05', nombre: 'Detail Pincel Redondo Sintético No. 2/0', precio: 3.90, tipo: 'Pincel' },
    { id: 'ac-06', nombre: 'Detail Pincel Redondo Sintético No. 2', precio: 4.05, tipo: 'Pincel' },
    { id: 'ac-07', nombre: 'Xpress Color 401 Blanco Templario 18ml', precio: 4.20, tipo: 'Pintura' },
    { id: 'ac-08', nombre: 'Game Color 055 Dorado Pulido 18ml', precio: 3.30, tipo: 'Pintura' },
    { id: 'ac-09', nombre: 'Game Color 051 Negro 18ml', precio: 3.30, tipo: 'Pintura' },
    { id: 'ac-10', nombre: 'Game Color 052 Plata 18ml', precio: 3.30, tipo: 'Pintura' },
    { id: 'ac-11', nombre: 'Game Color 010 Rojo Sanguina 18ml', precio: 3.30, tipo: 'Pintura' },
    { id: 'ac-12', nombre: 'Game Color 022 Azul Ultramar 18ml', precio: 3.30, tipo: 'Pintura' },
    { id: 'ac-13', nombre: 'Game Color 030 Verde Goblin 18ml', precio: 3.30, tipo: 'Pintura' },
    { id: 'ac-14', nombre: 'Game Color 034 Blanco Hueso 18ml', precio: 3.30, tipo: 'Pintura' },
    { id: 'ac-15', nombre: 'Game Color 043 Marrón Bichos 18ml', precio: 3.30, tipo: 'Pintura' },
    { id: 'ac-16', nombre: 'Barniz Poliuretano Mate 500ml', precio: 18.70, tipo: 'Barniz' },
    { id: 'ac-17', nombre: 'Barniz Acrílico Mate en Aerosol 400ml', precio: 14.10, tipo: 'Barniz' }
  ]
};
