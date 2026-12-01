# Style guide

This book uses a controlled technical style based on ASD-STE100. These rules keep every chapter short, direct, and consistent.

## 1. Write short sentences.

Keep one fact per sentence. Stay under 20 words.

Bad:

> The allocator frees the object when the last reference ends, and a dangling reference still points at the freed slot.

Good:

> The reference count reaches zero. The allocator frees the object. A dangling reference still points to the slot.

## 2. Use active voice.

Name the actor that performs the action.

Bad:

> The page table is read by the page walk.

Good:

> The page walk reads the page table.

## 3. Use present tense for behavior and imperative for steps.

State facts in present tense. Write instructions as direct commands.

Bad:

> The offset would then be added by the reader.

Good:

> Add the offset. Read the field.

## 4. Use one word for one meaning.

Follow the glossary. Do not substitute synonyms or metaphors.

Bad:

> A mistake can kill the console during the fight in kernel space.

Good:

> A bad write can panic the device in kernel space.

## 5. Use American English spelling.

Write defense, optimization, uninitialized, randomize, stabilize, and behavior.

Bad:

> Compiler optimisation randomises the layout.

Good:

> Compiler optimization randomizes the layout.

## 6. Write verifiable steps.

Every instruction ends in a checkable result.

Bad:

> Familiarize yourself with the allocator.

Good:

> Allocate two objects. Free the first. Check whether the next allocation reuses the slot.

## 7. Keep symbols out of prose.

Use words in prose. Keep arrows and math symbols inside code blocks.

Bad:

> leak → read → write → control

Good:

> The ladder runs leak, read, write, and control.

## 8. Put the topic first.

Start each sentence with its subject.

Bad:

> After the boot chain completes, the kernel starts.

Good:

> The boot chain completes. The kernel starts.

## 9. Keep paragraphs short.

Limit each paragraph to five sentences.

## 10. State what is missing.

Mark outlines as outlines. Mark open questions as open.

## Chapter template

Every chapter follows one structure:

1. **Status**: outline, draft, or complete.
2. **Purpose**: one sentence stating the goal.
3. **Before you read**: clickable links to prerequisite chapters.
4. **Concepts**: short sections with diagrams and code.
5. **Exercise**: reproducible steps on a lab device.
6. **Gate**: verifiable checklist items.

The [glossary](appendix-a-glossary.md) fixes every technical term. Update the glossary before you introduce a new term.
