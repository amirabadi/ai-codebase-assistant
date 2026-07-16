# معرفی پروژه(فارسی)
این پروژه یک دستیار هوشمند کد (AI Code Assistant) است که با استفاده از تکنیک RAG (Retrieval-Augmented Generation) به سؤالات کاربران درباره یک Repository پاسخ می‌دهد.

این پروژه با زبان برنامه‌نویسی Python توسعه داده شده است. در ابتدا Repository موردنظر خوانده می‌شود و محتوای فایل‌ها به بخش‌های کوچک‌تر (Chunk) تقسیم می‌شود. سپس برای هر Chunk، بردارهای Embedding تولید شده و همراه با Metadata (مانند مسیر فایل، موقعیت شروع و پایان Chunk) در پایگاه داده برداری ChromaDB ذخیره می‌شوند.

هنگامی که کاربر سؤالی مطرح می‌کند، ابتدا سؤال به Embedding تبدیل می‌شود و نزدیک‌ترین Chunkها از ChromaDB بازیابی می‌شوند. در نهایت، این اطلاعات به مدل زبانی اجراشده توسط Ollama ارسال می‌شود تا پاسخ نهایی بر اساس محتوای واقعی Repository تولید شود.

# Introduction

This project is an AI Code Assistant that uses the Retrieval-Augmented Generation (RAG) technique to answer questions about a source code repository.

The project is written in Python. It first reads the repository, then splits each file into smaller chunks. An embedding vector is generated for each chunk and stored in ChromaDB along with its metadata, such as the file path and chunk boundaries.

When a user asks a question, the question is converted into an embedding vector. The system retrieves the most relevant chunks from ChromaDB based on vector similarity. Finally, the retrieved context is sent to a locally running LLM through Ollama, which generates an answer based on the repository content.