# Research Report

## Research Question
What is retrieval-augmented generation?

## Key Findings

### Retrieval-augmented generation
Retrieval-augmented generation (RAG) is a technique that enables large language models (LLMs) to retrieve and incorporate new information from external data sources. With RAG, LLMs first refer to a specified set of documents, then respond to user queries. These documents supplement information from the LLM's pre-existing training data. This allows LLMs to use non-public, domain-specific or updated information that is not available in the LLM's original training data. For example, this enables LLM-based chatbots to access internal company data or generate responses based on authoritative sources. The technique was first proposed in 2020 and has since become a widely adopted approach in modern AI systems.
RAG improves LLMs by incorporating information retrieval before generating responses. Unlike LLMs that solely rely on their static training data, RAG pulls relevant text from databases, uploaded documents, or web sources. According to Ars Technica, "RAG is a way of improving LLM performance, in essence by blending the LLM process with a web search or other document look-up process to help LLMs stick to the facts." This method helps reduce AI hallucinations, which have caused chatbots to describe policies that don't exist, or recommend nonexistent legal cases to lawyers that are looking for citations to support their arguments.
RAG also reduces the need to retrain LLMs with new data, saving on computational and financial costs. Beyond efficiency gains, RAG also allows LLMs to include sources in their responses, so users can verify the cited sources. This provides greater transparency, as users can cross-check retrieved content to ensure accuracy and relevance.
The term retrieval-augmented generation (RAG) was introduced in a 2020 paper that described combining a parametric language model with a non-parametric external memory accessed through retrieval at inference time. [1]

### Vector database
A vector database, vector store or vector search engine is a database that stores and retrieves embeddings of data in vector space. Vector databases typically implement approximate nearest neighbor algorithms so users can search for records semantically similar to a given input, unlike traditional databases which primarily look up records by exact match. Use-cases for vector databases include similarity search, semantic search, multi-modal search, recommendations engines, object detection, and retrieval-augmented generation (RAG).
Vector embeddings are mathematical representations of data in a high-dimensional space. In this space, each dimension corresponds to a feature of the data, with the number of dimensions ranging from a few hundred to tens of thousands, depending on the complexity of the data being represented. Each data item is represented by one vector in this space. Words, phrases, or entire documents, as well as images, audio, and other types of data, can all be vectorized.
These feature vectors may be computed from the raw data using machine learning methods such as feature extraction algorithms, word embeddings or deep learning networks. The goal is that semantically similar data items receive feature vectors close to each other.
Vector retrieval can be combined with metadata filtering, lexical or sparse retrieval, graph-based retrieval, and multimodal retrieval to support a range of filtered and hybrid retrieval workflows. [2]

### Prompt engineering
Prompt engineering is the process of structuring natural language inputs (known as prompts) to produce specified outputs from a generative AI model. Context engineering is the related area of software engineering that focuses on the management of non-prompt and prompt contexts supplied to the GenAI model, such as system instructions, metadata, API tools and tokens.
It can also be defined as the practice of designing and refining input instructions given to a generative AI model to produce more accurate, relevant, or useful outputs. Effective prompt engineering involves understanding how a model interprets language, and may include techniques such as few-shot prompting, chain-of-thought prompting, and role assignment. 
During the 2020s AI boom, prompt engineering became regarded as a business capability across corporations and industries. Employees with the title prompt engineer were hired to create prompts that would increase productivity and efficacy, although the individual title has since become less common amid AI models that produce better prompts than humans and corporate training in prompting for general employees. 
Common prompting techniques include multi-shot, chain-of-thought, and tree-of-thought prompting, as well as assigning roles to the model. Automated prompt generation methods, such as retrieval-augmented generation (RAG), provide for greater accuracy and a wider scope of functions for prompt engineers. Prompt injection is a type of cybersecurity attack that targets machine learning models through malicious prompts. [3]

### Knowledge cutoff
In machine learning, a knowledge cutoff (or data cutoff) is the point in time beyond which a large language model has not been trained on new data. Since large language models are pretrained, any model's knowledge is fixed at what it was trained on before deployment; information about events after this date is absent from the model's training data. The model cannot access information about later events without a system for real-time data access such as retrieval-augmented generation, which fetches new information from an external database.
Knowledge cutoffs can introduce limitations like hallucinations, where the model generates confident (but false) statements, information gaps, and reduced accuracy on evolving knowledge. Research has shown that knowledge cutoffs have safety-critical implications in domains such as healthcare, where outdated knowledge can lead to harmful recommendations. In the clinical domain, models with a later knowledge cutoff had greater accuracy on questions reflecting newer guidelines. [4]

### Gemini Notebook
Gemini Notebook, formerly known as NotebookLM, is an online research and note-taking retrieval-augmented generation tool developed by Google Labs that uses artificial intelligence (AI), specifically Google Gemini, to assist users in interacting with their documents.
Gemini Notebook is known for its Audio Overviews feature, which generates podcast-like discussions about the uploaded content. Google describes Gemini Notebook as a "virtual research assistant". People involved in the product's creation include popular science author Steven Johnson and product manager Raiza Martin.
Another feature is Video Overviews, which turn uploaded content into AI-generated video summaries with narration and visuals. Gemini Notebook is powered by Google's latest Gemini models. [5]

### Douwe Kiela
Douwe Kiela is a Dutch-American research scientist and entrepreneur working in the field of artificial intelligence with a focus on machine learning and natural language processing. He is a research scientist director at Google DeepMind. He previously co-founded and served as CEO of Contextual AI, an enterprise software company that provides a platform for building grounded AI agents for enterprise knowledge bases.
He previously led the research team at Meta AI that introduced the RAG approach in 2020, co-authoring the foundational paper "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." Kiela also served as Head of Research at Hugging Face and is an adjunct professor in Symbolic Systems at Stanford University. [6]

## Evidence Assessment

Sufficient relevant evidence collected.

## References

[1] Retrieval-augmented generation — https://en.wikipedia.org/?curid=75229858

[2] Vector database — https://en.wikipedia.org/?curid=74020014

[3] Prompt engineering — https://en.wikipedia.org/?curid=69071767

[4] Knowledge cutoff — https://en.wikipedia.org/?curid=80445288

[5] Gemini Notebook — https://en.wikipedia.org/?curid=77746857

[6] Douwe Kiela — https://en.wikipedia.org/?curid=81451909