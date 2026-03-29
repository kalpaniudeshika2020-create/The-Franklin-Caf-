const fs = require('fs');

async function downloadImage() {
    try {
        const res = await fetch('https://ibb.co/jnctc9k');
        const text = await res.text();
        const match = text.match(/<meta property="og:image" content="([^"]+)"/);
        if (match && match[1]) {
            const imgUrl = match[1];
            console.log("Found direct URL:", imgUrl);
            
            const imgRes = await fetch(imgUrl);
            const arrayBuffer = await imgRes.arrayBuffer();
            const buffer = Buffer.from(arrayBuffer);
            
            fs.mkdirSync('images', { recursive: true });
            fs.writeFileSync('images/about_custom.webp', buffer);
            console.log("Successfully saved to images/about_custom.webp");
        } else {
            console.log("Direct URL not found in meta tags.");
        }
    } catch (e) {
        console.error("Error:", e);
    }
}
downloadImage();
