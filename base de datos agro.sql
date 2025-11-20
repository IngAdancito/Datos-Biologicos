-- Longitud de cada secuencia
SELECT 
    s.id,
    s.species_id,
    e.scientific_name,
    s.length
FROM secuencia s
JOIN especie e ON e.id = s.species_id;

-- Promedios por especie
SELECT 
    e.scientific_name,
    AVG(s.length) AS promedio_longitud
FROM secuencia s
JOIN especie e ON e.id = s.species_id
GROUP BY e.scientific_name;

-- Valores mínimos y máximos por especie
SELECT 
    e.scientific_name,
    MIN(s.length) AS longitud_minima,
    MAX(s.length) AS longitud_maxima
FROM secuencia s
JOIN especie e ON e.id = s.species_id
GROUP BY e.scientific_name;

-- funcion
CREATE OR REPLACE FUNCTION calcular_gc(seq TEXT)
RETURNS NUMERIC AS $$
DECLARE
    total BIGINT;
    g_count BIGINT;
    c_count BIGINT;
BEGIN
    total := LENGTH(seq);

    -- Contar G sin usar regex
    g_count := LENGTH(seq) - LENGTH(REPLACE(seq, 'G', ''));
    g_count := g_count + (LENGTH(seq) - LENGTH(REPLACE(seq, 'g', '')));

    -- Contar C sin usar regex
    c_count := LENGTH(seq) - LENGTH(REPLACE(seq, 'C', ''));
    c_count := c_count + (LENGTH(seq) - LENGTH(REPLACE(seq, 'c', '')));

    RETURN ((g_count + c_count)::NUMERIC / total) * 100;
END;
$$ LANGUAGE plpgsql STRICT;

-- vista
CREATE OR REPLACE VIEW comparacion_gc AS
SELECT 
    e.scientific_name AS especie,
    s.seq_id AS identificador,
    calcular_gc(s.sequence) AS gc_porcentaje
FROM secuencia s
JOIN especie e ON e.id = s.species_id;


SELECT * FROM comparacion_gc;

-- Trigger: impedir secuencias con menos de 100 bases

CREATE OR REPLACE FUNCTION validar_longitud()
RETURNS trigger AS $$
BEGIN
    IF length(NEW.secuencia) < 100 THEN
        RAISE EXCEPTION 'La secuencia tiene menos de 100 bases (%). No se puede insertar.', length(NEW.secuencia);
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_validar_longitud
BEFORE INSERT ON secuencia
FOR EACH ROW
EXECUTE FUNCTION validar_longitud();





