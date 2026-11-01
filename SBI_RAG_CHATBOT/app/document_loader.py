
from pathlib import Path
from langchain_core.documents import Document
import frontmatter

DATA_PATH = Path("data/raw/markdown")
def load_md_documents():
   documents = []
   for path in DATA_PATH.rglob("*.md"):
      if path .name.lower== "readme.md":
         continue
      try:
         post = frontmatter.load(path)
         metadata = post.metadata 

         content = post.content.strip()

         if not content:
                continue

         metadata["source"] = str(path)
         metadata["filename"] = path.name

         documents.append(
                Document(
                    page_content=content,
                    metadata=metadata
                )
            )

      except Exception as error:
            print(f"Error loading {path}: {error}")
   return documents
      