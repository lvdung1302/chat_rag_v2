export function removeFileV2(
  index: number,
  uploadedFiles: File[],
  collectionNames: string[],
  selectedFileIndex: number | null,
): {
  newFiles: File[]
  newCollectionNames: string[]
  newSelectedFileIndex: number | null
} {
  const newFiles = uploadedFiles.filter((_, i) => i !== index)
  const newCollectionNames = collectionNames.filter((_, i) => i !== index)

  let newSelectedFileIndex = selectedFileIndex

  if (selectedFileIndex === index) {
    newSelectedFileIndex = null
  } else if (selectedFileIndex !== null && selectedFileIndex > index) {
    newSelectedFileIndex = selectedFileIndex - 1
  }

  return {
    newFiles,
    newCollectionNames,
    newSelectedFileIndex,
  }
}
