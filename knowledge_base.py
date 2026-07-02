from typing import TypedDict, List, Dict

class Item(TypedDict):
    name:str
    description:str

class subCategory(TypedDict):
    name:str
    items: List[Item]

class Category(TypedDict):
    name:str
    sub_categories: List[subCategory]

knowledgeBase = Dict[str, Category]

knowledge_base: knowledgeBase = {
    "Software Architecture": {
        "name": "Software Architecture",
        "sub_categories": [
            {
                "name": "Architecture Patterns & Styles",
                "items": [
                    {
                        "name": "Layered Architecture",
                        "description": "A layered architecture organizes software into horizontal layers, where each layer has a specific responsibility and serves the layer above it. It is applied in most enterprise applications (e.g., web apps) to separate concerns like UI, business logic, and data access. This pattern promotes high cohesion within each layer and low coupling by ensuring layers communicate only through defined interfaces. A close alternative is the Microservices pattern, but layered architectures are simpler and preferred for monolithic applications. The key takeaway is that it's a classic, foundational pattern for creating clear separation of responsibilities."
                    },
                    {
                        "name":"Call and Return",
                        "description":"Call and Returnr architecture organizes a program as a main routine that invokes subroutines,which in turn may call other subroutines,with each call eventually returning control to its caller.It is applied in virtually all procedural and structured programming systems,such as command-line utilities and batch processing scripts.This pattern promotes modularity by breaking complex tasks into smaller,manageable functions and ensures predictable control flow through a clear hierarchy of execution.A close alternative is the Event-Driven pattern,but call-and-return is simpler,synchronous,and ideal for tasks that follow a predictable,step-by-step sequence.The key takeaway is that it is the most fundamental way to structure sequential logic,much like a manager delegating tasks to employees and waiting for each to report back before proceeding."
                    },
                    {
                        "name":"Pipes and filters",
                        "descriptions":"Pipes and filters architecture breaks a complex processing task into a series of independent components,called filters,that transfrom data as it passes through the connecting conduits called pipes.It is applied in data processing pipelines,such as ETL(Extract,Transform,Load) systems and Unix shell scripting where commands are chained together.This pattern prompotes high reusability and flexibility because filters are more linear and deterministic,whereas blackboards involve shared,dynamic data access.The key takeaway is that it is ideal for stream processing,where data flows like an assembly line and each function performs a single well-defined transformation."
                    },
                    {
                        "name":"Blackboard",
                        "description":"Blackboard architecture centers around a global, shared data repository (the blackboard) that multiple independent knowledge sources read from and write to, coordinating their efforts through a central control component. It is applied in complex, unstructured problem-solving domains like speech recognition, vehicle navigation, and AI systems where no single algorithm can solve the entire problem. This pattern promotes flexibility and collaboration because new knowledge sources can be added without modifying existing ones. A close alternative is the Pipes and Filters pattern, but blackboard is more dynamic and non-linear, allowing sources to react opportunistically to changes in the shared data. The key takeaway is that it's like a group of experts solving a mystery, each contributing clues and insights on a shared whiteboard as they become available."
                    }
                ]
            },
            # ... More sub-categories
        ]
    },
    # ... More categories
}