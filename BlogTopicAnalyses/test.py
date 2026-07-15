from langchain_text_splitters import MarkdownHeaderTextSplitter
from markdown import md

headers_to_split_on = [
    ("#", "Header 1"),
    ("##", "Header 2"),
    ("###", "Header 3"),
]

markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on)
md_header_splits = markdown_splitter.split_text( md )

for doc in md_header_splits:
    headings = list( doc.metadata.items() )
    
    if headings is None  or  len(headings) == 0:
        print( "Header: None" )
    else:
        print( f"Header: {headings[-1][1]}" )
    
    print( doc.page_content )
    print( "------------------------\n\n" )