"use client"

import { useState, useRef } from "react"
import { Button } from "@/components/ui/button"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { FileTextIcon, X, CheckCircle2, Plus, Sparkles, Settings } from "lucide-react"
import ReactMarkdown from "react-markdown"
import { uploadFileV2 } from "./upload-file-v2"
import { askV2 } from "./ask-v2"
import { removeFileV2 } from "./remove-file-v2"

const MODELS = [
  { id: "gemini-2.5-flash", label: "Gemini" },
  { id: "llama-3.1-8b-instant", label: "Groq" },
  { id: "llama3.1:8b", label: "Ollama" },
  { id: "auto", label: "Auto" },
]

export function ModelSelectorInput() {
  const [selectedModel, setSelectedModel] = useState("gemini-2.5-flash")
  const [inputValue, setInputValue] = useState("")
  const [uploadedFiles, setUploadedFiles] = useState<File[]>([])
  const [collectionNames, setCollectionNames] = useState<string[]>([])
  const [selectedFileIndex, setSelectedFileIndex] = useState<number | null>(null)
  const [response, setResponse] = useState("")
  const [loading, setLoading] = useState(false)
  
  const [showUploadMenu, setShowUploadMenu] = useState(false)
  const fileInputRef = useRef<HTMLInputElement>(null)

  const modelLabel = MODELS.find((m) => m.id === selectedModel)?.label || "AI"

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files
    if (files && files.length > 0) {
      const newFiles = Array.from(files)
      setUploadedFiles((prev) => [...prev, ...newFiles])

      for (const file of newFiles) {
        setLoading(true)
        await uploadFileV2(
          file,
          (collectionName, fileName) => {
            setCollectionNames((prev) => [...prev, collectionName])
            setResponse(`✅ Uploaded: ${fileName}`)
            setSelectedFileIndex((prev) => (prev === null ? 0 : prev))
          },
          (fileName) => {
            setResponse(`❌ Failed to upload: ${fileName}`)
          },
        )
        setLoading(false)
      }
    }

    if (fileInputRef.current) fileInputRef.current.value = ""
    setShowUploadMenu(false)
  }

  const handleSend = async () => {
    if (!inputValue.trim()) return setResponse("⚠️ Please enter a question.")
    if (collectionNames.length === 0) return setResponse("⚠️ Please upload at least one file first.")
    if (selectedFileIndex === null) return setResponse("⚠️ Please select a file to query.")

    setLoading(true)
    await askV2(
      inputValue,
      collectionNames[selectedFileIndex],
      selectedModel,
      (answer) => {
        setResponse(answer)
      },
      () => {
        setResponse("❌ Failed to get answer.")
      },
    )
    setLoading(false)
  }

  const removeFile = (index: number) => {
    const { newFiles, newCollectionNames, newSelectedFileIndex } = removeFileV2(
      index,
      uploadedFiles,
      collectionNames,
      selectedFileIndex,
    )
    setUploadedFiles(newFiles)
    setCollectionNames(newCollectionNames)
    setSelectedFileIndex(newSelectedFileIndex)
  }

  return (
    <div className="flex items-center justify-center w-full h-auto p-4 text-white bg-black">
      <div className="w-full max-w-3xl space-y-8">
        <div className="mb-12 text-center">
          <h1 className="mb-2 text-5xl font-light tracking-tight">
            Build your ideas with <span className="font-semibold">{modelLabel}</span>
          </h1>
        </div>

        {/* Main Input Card */}
        <div className="p-6 space-y-4 border bg-zinc-900 border-zinc-800 rounded-2xl">
          <div className="space-y-2">
            <label className="text-sm text-gray-400">Describe your idea</label>
            <textarea
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              placeholder="Ask about your documents..."
              className="w-full h-32 p-4 text-white border rounded-lg outline-none resize-none bg-zinc-800 border-zinc-700 placeholder:text-gray-500 focus:border-blue-500 focus:ring-1 focus:ring-blue-500"
            />
          </div>

          <div className="flex items-center justify-between gap-4">
            {/* Left: Model Selector */}
            <Select value={selectedModel} onValueChange={setSelectedModel}>
              <SelectTrigger className="w-auto h-10 px-3 text-white border rounded-lg bg-zinc-800 border-zinc-700 hover:bg-zinc-700">
                <Settings className="w-4 h-4 mr-2" />
                <SelectValue placeholder="Select model" />
              </SelectTrigger>
              <SelectContent className="text-white bg-zinc-800 border-zinc-700">
                {MODELS.map((model) => (
                  <SelectItem key={model.id} value={model.id}>
                    {model.label}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>

            {/* Right: Action Buttons */}
            <div className="flex items-center gap-2">
              <div className="relative">
                <Button
                  variant="ghost"
                  size="icon"
                  className="w-10 h-10 text-gray-400 hover:text-white hover:bg-zinc-800"
                  onClick={() => setShowUploadMenu(!showUploadMenu)}
                >
                  <Plus className="w-5 h-5" />
                </Button>

                {showUploadMenu && (
                  <div className="absolute right-0 z-10 mb-2 border rounded-lg shadow-lg bottom-full bg-zinc-800 border-zinc-700">
                    <button
                      onClick={() => {
                        const input = document.createElement("input")
                        input.type = "file"
                        input.accept = "image/*"
                        input.onchange = (e) => {
                          const event = e as any
                          handleFileUpload({ target: { files: event.target.files } } as any)
                        }
                        input.click()
                      }}
                      className="block w-full px-4 py-2 text-sm text-left text-gray-300 hover:bg-zinc-700 hover:text-white first:rounded-t-lg"
                    >
                      📷 Upload Image
                    </button>
                    <button
                      onClick={() => {
                        const input = document.createElement("input")
                        input.type = "file"
                        input.accept = ".txt,.doc,.docx"
                        input.onchange = (e) => {
                          const event = e as any
                          handleFileUpload({ target: { files: event.target.files } } as any)
                        }
                        input.click()
                      }}
                      className="block w-full px-4 py-2 text-sm text-left text-gray-300 hover:bg-zinc-700 hover:text-white"
                    >
                      📄 Upload Text
                    </button>
                    <button
                      onClick={() => {
                        const input = document.createElement("input")
                        input.type = "file"
                        input.accept = ".csv,.xls,.xlsx"
                        input.onchange = (e) => {
                          const event = e as any
                          handleFileUpload({ target: { files: event.target.files } } as any)
                        }
                        input.click()
                      }}
                      className="block w-full px-4 py-2 text-sm text-left text-gray-300 hover:bg-zinc-700 hover:text-white"
                    >
                      📊 Upload CSV
                    </button>
                    <button
                      onClick={() => {
                        const input = document.createElement("input")
                        input.type = "file"
                        input.accept = ".pdf"
                        input.onchange = (e) => {
                          const event = e as any
                          handleFileUpload({ target: { files: event.target.files } } as any)
                        }
                        input.click()
                      }}
                      className="block w-full px-4 py-2 text-sm text-left text-gray-300 hover:bg-zinc-700 hover:text-white last:rounded-b-lg"
                    >
                      📕 Upload PDF
                    </button>
                  </div>
                )}
              </div>

              {/* Build/Send */}
              <Button
                onClick={handleSend}
                disabled={loading}
                className="h-10 px-6 text-sm font-medium text-white bg-blue-600 rounded-lg hover:bg-blue-700"
              >
                {loading ? "Building..." : "Build"}
              </Button>
            </div>
          </div>
        </div>

        {/* File List */}
        {uploadedFiles.length > 0 && (
          <div className="space-y-2">
            <p className="text-xs text-gray-400">
              {uploadedFiles.length} document{uploadedFiles.length !== 1 ? "s" : ""} uploaded
              {selectedFileIndex !== null && ` • Selected: ${uploadedFiles[selectedFileIndex].name}`}
            </p>
            <div className="grid grid-cols-1 gap-2">
              {uploadedFiles.map((file, index) => (
                <div
                  key={index}
                  onClick={() => setSelectedFileIndex(index)}
                  className={`flex items-center justify-between px-4 py-3 rounded-lg cursor-pointer transition-colors ${
                    selectedFileIndex === index
                      ? "bg-blue-900 border border-blue-500"
                      : "bg-zinc-800 border border-zinc-700 hover:bg-zinc-700"
                  }`}
                >
                  <div className="flex items-center flex-1 min-w-0 gap-3">
                    {selectedFileIndex === index && <CheckCircle2 className="flex-shrink-0 w-5 h-5 text-blue-400" />}
                    <FileTextIcon className="flex-shrink-0 w-5 h-5 text-gray-400" />
                    <span className="text-sm truncate">{file.name}</span>
                  </div>
                  <button
                    onClick={(e) => {
                      e.stopPropagation()
                      removeFile(index)
                    }}
                    className="flex-shrink-0 p-1 text-white transition-opacity bg-red-600 rounded-full hover:opacity-80"
                  >
                    <X className="w-4 h-4" />
                  </button>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Response Section */}
        {response && (
          <div className="p-6 border bg-zinc-900 border-zinc-800 rounded-2xl">
            <div className="p-4 overflow-y-auto text-sm prose text-gray-200 border rounded-lg bg-zinc-800 border-zinc-700 prose-invert max-w-none">
              {loading ? (
                "⏳ Processing..."
              ) : (
                <ReactMarkdown
                  components={{
                    h1: ({ node, ...props }) => <h1 className="mt-4 mb-2 text-xl font-bold text-white" {...props} />,
                    h2: ({ node, ...props }) => <h2 className="mt-3 mb-2 text-lg font-bold text-white" {...props} />,
                    h3: ({ node, ...props }) => <h3 className="mt-2 mb-1 font-bold text-white" {...props} />,
                    p: ({ node, ...props }) => <p className="mb-2 leading-relaxed" {...props} />,
                    ul: ({ node, ...props }) => <ul className="mb-2 ml-4 list-disc" {...props} />,
                    ol: ({ node, ...props }) => <ol className="mb-2 ml-4 list-decimal" {...props} />,
                    li: ({ node, ...props }) => <li className="mb-1" {...props} />,
                    strong: ({ node, ...props }) => <strong className="font-bold text-white" {...props} />,
                    em: ({ node, ...props }) => <em className="italic text-gray-300" {...props} />,
                    code: ({ node, ...props }) => (
                      <code className="px-2 py-1 font-mono text-xs text-yellow-300 rounded bg-zinc-900" {...props} />
                    ),
                    pre: ({ node, ...props }) => (
                      <pre className="p-3 mb-2 overflow-x-auto rounded bg-zinc-900" {...props} />
                    ),
                    blockquote: ({ node, ...props }) => (
                      <blockquote className="pl-3 mb-2 text-gray-300 border-l-2 border-blue-500" {...props} />
                    ),
                  }}
                >
                  {response}
                </ReactMarkdown>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
