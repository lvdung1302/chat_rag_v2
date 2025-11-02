export async function uploadFileV2(
  file: File,
  onSuccess: (collectionName: string, fileName: string) => void,
  onError: (fileName: string) => void,
): Promise<void> {
  const formData = new FormData()
  formData.append("file", file)

  try {
    const res = await fetch("http://127.0.0.1:8000/upload-file-v2", {
      method: "POST",
      body: formData,
    })

    if (!res.ok) throw new Error("Failed to upload file")
    const data = await res.json()
    onSuccess(data.collection_name, file.name)
  } catch (err) {
    console.error("[v0] Upload error:", err)
    onError(file.name)
  }
}
