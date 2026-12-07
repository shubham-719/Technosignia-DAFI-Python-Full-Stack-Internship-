// Practice: Fetch API basics with async/await (Node 18+ built-in fetch)

async function fetchPostsByUser(userId) {
  const url = `https://jsonplaceholder.typicode.com/posts?userId=${userId}`;

  try {
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`HTTP Error: ${response.status}`);
    }

    const posts = await response.json();
    const titles = posts.slice(0, 3).map((post, idx) => `${idx + 1}. ${post.title}`);

    console.log(`Fetched ${posts.length} posts for User #${userId}. Top 3 titles:`);
    titles.forEach((t) => console.log("  " + t));
  } catch (error) {
    console.error("Fetch failed (check internet connection):", error.message);
  }
}

fetchPostsByUser(1);
