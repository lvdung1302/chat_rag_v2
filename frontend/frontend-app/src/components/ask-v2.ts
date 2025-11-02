export async function askV2(
  question: string,
  collectionName: string,
  model: string,
  onSuccess: (answer: string) => void,
  onError: () => void,
): Promise<void> {
  try {
    const res = await fetch("http://127.0.0.1:8000/ask-v2", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        question,
        collection_name: collectionName,
        model,
      }),
    })

    const data = await res.json()
    onSuccess(data.answer || "No response received.")
  } catch (err) {
    console.error("[v0] Ask error:", err)
    onError()
  }
}
