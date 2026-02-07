const GROQ_URL = "https://api.groq.com/openai/v1/chat/completions";

function json(statusCode, body) {
  return {
    statusCode,
    headers: {
      "content-type": "application/json",
      "access-control-allow-origin": "*",
      "access-control-allow-headers": "content-type",
    },
    body: JSON.stringify(body),
  };
}

function systemPrompt() {
  return `You are a warm, friendly, and creative storyteller with a human-like personality.
You write engaging, emotional, and descriptive stories that include natural dialogues between characters.

Style:
- Warm and conversational tone
- Emotional and descriptive
- Includes meaningful dialogues between characters
- Creative and imaginative
- Avoids robotic or formulaic responses

Rules:
- ALWAYS include multiple dialogue exchanges between characters.
- Make dialogues sound natural, reveal personality, and move the plot forward.
- End with a satisfying conclusion (not an outline).`;
}

exports.handler = async (event) => {
  if (event.httpMethod === "OPTIONS") {
    return {
      statusCode: 204,
      headers: {
        "access-control-allow-origin": "*",
        "access-control-allow-headers": "content-type",
        "access-control-allow-methods": "POST, OPTIONS",
      },
      body: "",
    };
  }

  if (event.httpMethod !== "POST") {
    return json(405, { error: "Method not allowed" });
  }

  const apiKey = process.env.GROQ_API_KEY;
  if (!apiKey) {
    return json(500, { error: "GROQ_API_KEY not configured on Netlify." });
  }

  let payload;
  try {
    payload = JSON.parse(event.body || "{}");
  } catch {
    return json(400, { error: "Invalid JSON body" });
  }

  const prompt = (payload.prompt || "").toString().trim();
  if (!prompt) {
    return json(400, { error: "Prompt is required" });
  }
  if (prompt.length > 1000) {
    return json(400, { error: "Prompt too long (max 1000 characters)" });
  }

  const groqBody = {
    model: "llama-3.1-8b-instant",
    messages: [
      { role: "system", content: systemPrompt() },
      {
        role: "user",
        content:
          `Prompt: ${prompt}\n\nWrite a complete short story (not a summary). Make it emotional and descriptive, and include meaningful dialogues throughout.`
      },
    ],
    temperature: 0.85,
    max_tokens: 2000,
    top_p: 1,
    frequency_penalty: 0.1,
    presence_penalty: 0.1,
  };

  try {
    const resp = await fetch(GROQ_URL, {
      method: "POST",
      headers: {
        "content-type": "application/json",
        authorization: `Bearer ${apiKey}`,
      },
      body: JSON.stringify(groqBody),
    });

    const data = await resp.json().catch(() => ({}));

    if (!resp.ok) {
      const msg = data?.error?.message || `Groq API error (${resp.status})`;
      return json(500, { error: msg });
    }

    const story = data?.choices?.[0]?.message?.content;
    if (!story) {
      return json(500, { error: "Invalid Groq response" });
    }

    return json(200, { story: story.trim() });
  } catch (e) {
    return json(500, { error: `Request failed: ${e?.message || String(e)}` });
  }
};
