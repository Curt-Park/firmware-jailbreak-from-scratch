# Style guide

This book is written in a controlled style. The rules keep the text short, clear, and consistent.

## 1. Write short sentences.

One sentence gives one fact. Do not go over twenty words.

Bad:

> The allocator frees the object when the last reference dies, and a dangling reference still points at the freed slot.

Good:

> The last reference dies. The allocator frees the object. A dangling reference still points at the slot.

## 2. Use the active voice.

Say who does the thing.

Bad:

> The page table is read by the walk.

Good:

> The walk reads the page table.

## 3. Use the present tense and the imperative.

Write what code does in the present. Write steps as commands.

Bad:

> The offset would then be added by the reader.

Good:

> Add the offset. Read the field.

## 4. Use one word for one meaning.

The glossary fixes each word. Do not swap in a synonym.

Bad:

> The heap spray, also called a heap flood or mass allocation,

Good:

> The spray allocates many objects of one size class.

## 5. Write steps that a reader can verify.

Each step ends in a check.

Bad:

> Familiarise yourself with the allocator.

Good:

> Allocate two objects. Free the first. Read the second.

## 6. Keep symbols out of prose.

Use words where words work. Symbols stay in code and in addresses.

Bad:

> leak → read → write → control

Good:

> The ladder runs leak, read, write, control.

## 7. Put the topic first.

Start with the thing you describe.

Bad:

> After the boot chain completes, the kernel starts.

Good:

> The boot chain completes. The kernel starts.

## 8. Keep paragraphs short.

Stop at five sentences.

## 9. Start each chapter with a purpose sentence.

One sentence. What the chapter does.

## 10. State what is missing.

A stub says it is a stub. An open question says it is open.

The [glossary](appendix-a-glossary.md) fixes the words. Change the glossary before you change your wording.
