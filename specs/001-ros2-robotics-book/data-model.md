# Data Model: ROS 2 Educational Module

## Content Entities

### Chapter
- **name**: String (e.g., "ROS 2 Fundamentals", "Python Agents with ROS 2", "Humanoid Modeling with URDF")
- **slug**: String (URL-friendly identifier, e.g., "chapter-1-ros2-fundamentals")
- **content**: MDX content with embedded code examples and explanations
- **learningObjectives**: Array of strings describing what students will learn
- **prerequisites**: Array of knowledge requirements (e.g., ["basic Python"], ["ROS 2 concepts"])
- **duration**: Estimated completion time in minutes
- **difficulty**: Enum ("beginner", "intermediate", "advanced")
- **exercises**: Array of practice problems with solutions

### CodeExample
- **id**: String (unique identifier within chapter)
- **title**: String (descriptive title of the example)
- **language**: String ("python", "xml", "bash", etc.)
- **code**: String (the actual code snippet)
- **description**: String (explanation of what the code does)
- **expectedOutput**: String (what the code should produce when run)
- **runnable**: Boolean (whether the example can be executed by students)

### Exercise
- **id**: String (unique identifier within chapter)
- **title**: String (descriptive title of the exercise)
- **description**: String (detailed instructions for the exercise)
- **difficulty**: Enum ("basic", "intermediate", "challenging")
- **solution**: CodeExample entity or String with solution approach
- **hints**: Array of strings with guidance for students

### LearningObjective
- **id**: String (unique identifier)
- **text**: String (what the student should be able to do after completing the chapter)
- **relatedChapter**: Reference to Chapter entity
- **measurable**: Boolean (can the objective be assessed/tested)

## Relationships

- Chapter 1-* CodeExample (one chapter contains many code examples)
- Chapter 1-* Exercise (one chapter contains many exercises)
- Chapter 1-* LearningObjective (one chapter has many learning objectives)

## Validation Rules

1. **Chapter Requirements**:
   - Each chapter must have 1-3 learning objectives
   - Each chapter must contain at least 2 code examples
   - Chapter content must be in MDX format
   - Difficulty must be specified
   - Duration estimate required

2. **CodeExample Requirements**:
   - Code must be syntactically correct for the specified language
   - Each example must have a description
   - Language must be specified
   - Runnable examples must include expected output

3. **Exercise Requirements**:
   - Each exercise must have a clear description
   - Difficulty level required
   - Solution or approach guidance must be provided

4. **LearningObjective Requirements**:
   - Text must be specific and measurable
   - Each objective must be linked to a chapter
   - Objective should align with chapter content

## State Transitions

Content development follows these states:
- `draft` → `review` → `approved` → `published`
- Only approved content is included in the final documentation