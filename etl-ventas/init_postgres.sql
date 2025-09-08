CREATE TABLE ventas (
    id SERIAL PRIMARY KEY,
    cliente_id INT,
    producto_id INT,
    monto NUMERIC,
    fecha DATE
);

INSERT INTO ventas (cliente_id, producto_id, monto, fecha) VALUES
(1, 1, 1200.50, '2025-09-01'),
(2, 2, 80.00, '2025-09-02'),
(3, 3, 25.00, '2025-09-03');
