from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from typing import Optional, Literal
from numpy import negative
from pydantic import BaseModel,  Field 
from torch import negative, positive
load_dotenv()

model = ChatGroq(groq_api_key=os.getenv("GROQ_API_KEY"),
        model = "openai/gpt-oss-120b")

json_schema = {

    "title": "Review",
    "description": "A review of a product or service",
    "type": "object",
    "properties": {
        "key_themes": {
            "type": "array",
            "items": {
                "type": "string"
            },
            "description": "list of key themes discussed in the review"
        },
        "summary": {
            "type": "string",
            "description": "explain summary"
        },
        "sentiment": {
            "type": "string",
            "enum": ["pos", "neg"],
            "description": "return sentiment as positive , negative or neutral"
        },
        "prons": {
            "$ref": "#/definitions/prons"
        },
        "cons": {
            "$ref": "#/definitions/cons"
        },
        "name": {
            "$ref": "#/definitions/name"
        }
    },
    "required": ["key_themes", "summary", "sentiment"]    
    }

structured_output = model.with_structured_output(json_schema)
result = structured_output.invoke("""A device is very useful in daily life and offers many advantages. It helps people 
                                  complete tasks quickly and makes communication, learning, and work easier. The device 
                                  is easy to use, saves time, and improves productivity. It is portable and can be used 
                                  anywhere, which adds to its convenience. However, there are also some disadvantages. 
                                  Devices can be expensive and may require regular maintenance. Overuse can cause 
                                  health problems such as eye strain or stress. Technical issues, battery problems, 
                                  and dependence on technology are also common concerns. 
                                  Overall, the device is helpful, but it should be used wisely and responsibly.""")

print(result)