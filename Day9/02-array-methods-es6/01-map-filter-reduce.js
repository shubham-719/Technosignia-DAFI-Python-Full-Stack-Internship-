// Practice: Array methods map(), filter(), and reduce()
const orders = [
  { id: 101, customer: "Aarav", category: "Electronics", amount: 15000, delivered: true },
  { id: 102, customer: "Priya", category: "Books", amount: 850, delivered: true },
  { id: 103, customer: "Rohan", category: "Electronics", amount: 22000, delivered: false },
  { id: 104, customer: "Sneha", category: "Clothing", amount: 3200, delivered: true },
  { id: 105, customer: "Vikram", category: "Electronics", amount: 9500, delivered: true }
];

// 1. filter(): Get delivered Electronics orders
const deliveredElectronics = orders.filter(
  (order) => order.delivered && order.category === "Electronics"
);

// 2. map(): Apply 10% loyalty discount and format summary strings
const discountedSummaries = deliveredElectronics.map((order) => ({
  id: order.id,
  customer: order.customer,
  finalAmount: order.amount * 0.9
}));

// 3. reduce(): Calculate total revenue from all delivered orders
const totalDeliveredRevenue = orders
  .filter((o) => o.delivered)
  .reduce((sum, order) => sum + order.amount, 0);

// 4. reduce(): Group order totals by category
const revenueByCategory = orders.reduce((acc, order) => {
  acc[order.category] = (acc[order.category] || 0) + order.amount;
  return acc;
}, {});

console.log("Delivered Electronics:", deliveredElectronics);
console.log("Discounted Summaries:", discountedSummaries);
console.log("Total Delivered Revenue:", totalDeliveredRevenue);
console.log("Revenue by Category:", revenueByCategory);
