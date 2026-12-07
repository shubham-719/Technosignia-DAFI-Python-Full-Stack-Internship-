// Practice: Promises, Promise.all, and async/await with try/catch

function simulateApiCall(endpoint, delayMs, shouldFail = false) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (shouldFail) {
        reject(new Error(`Request to ${endpoint} failed (500)`));
      } else {
        resolve({ endpoint, status: 200, timestamp: new Date().toISOString() });
      }
    }, delayMs);
  });
}

async function runAsyncWorkflow() {
  console.log("1. Starting sequential async call...");
  try {
    const profile = await simulateApiCall("/api/profile", 300);
    console.log("Profile Response:", profile);

    console.log("2. Running parallel requests with Promise.all...");
    const [posts, notifications] = await Promise.all([
      simulateApiCall("/api/posts", 250),
      simulateApiCall("/api/notifications", 200)
    ]);
    console.log("Parallel Responses:", { posts, notifications });

    console.log("3. Testing error handling...");
    await simulateApiCall("/api/restricted", 150, true);
  } catch (err) {
    console.error("Caught Error Gracefully:", err.message);
  }
}

runAsyncWorkflow();
