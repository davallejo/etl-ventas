db = db.getSiblingDB('ecommerce');
db.clientes.insertMany([
  {id: 1, nombre: "Juan", email: "juan@test.com"},
  {id: 2, nombre: "Maria", email: "maria@test.com"},
  {id: 3, nombre: "Pedro", email: "pedro@test.com"}
]);
