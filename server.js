const fs = require('fs');
const http = require('http');
const url = require('url');

// Read the JSON data
const jsonData = JSON.parse(fs.readFileSync('./dummy_data/amazon_dummy.json', 'utf8'));

const server = http.createServer((req, res) => {
  const parsedUrl = url.parse(req.url, true);
  
  // Enable CORS
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Content-Type', 'application/json');
  
  if (parsedUrl.pathname === '/orders') {
    res.writeHead(200);
    res.end(JSON.stringify(jsonData.orders));
  } else if (parsedUrl.pathname === '/inventory') {
    res.writeHead(200);
    res.end(JSON.stringify(jsonData.inventory));
  } else if (parsedUrl.pathname === '/') {
    res.writeHead(200);
    res.end(JSON.stringify({
      message: "Amazon Demo API",
      endpoints: {
        orders: "/orders",
        inventory: "/inventory"
      },
      data: jsonData
    }));
  } else {
    res.writeHead(404);
    res.end(JSON.stringify({ error: "Not found" }));
  }
});

const PORT = 3000;
server.listen(PORT, () => {
  console.log(`JSON Server running on http://localhost:${PORT}`);
  console.log(`Orders: http://localhost:${PORT}/orders`);
  console.log(`Inventory: http://localhost:${PORT}/inventory`);
});