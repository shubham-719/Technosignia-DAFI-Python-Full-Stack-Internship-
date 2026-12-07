// Working with an array of objects
const products = [
  { id: 1, name: "Wireless Mouse", price: 799, inStock: true },
  { id: 2, name: "Mechanical Keyboard", price: 2499, inStock: true },
  { id: 3, name: "USB-C Hub", price: 1299, inStock: false },
  { id: 4, name: "24-inch Monitor", price: 11500, inStock: true }
];

for (const item of products) {
  const status = item.inStock ? "Available" : "Out of Stock";
  console.log(`#${item.id} ${item.name} - Rs.${item.price} (${status})`);
}
