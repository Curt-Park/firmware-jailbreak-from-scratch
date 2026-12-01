# A. Glossary

One term, one meaning. This table fixes the words the book uses.

| Term | Meaning |
|---|---|
| **jailbreak** | to remove the restrictions that stop unsigned code |
| **jail** | the kernel structure that limits a process |
| **sandbox** | a policy profile that limits what a process may reach |
| **virtual address** | a number a process uses |
| **physical address** | a location in RAM |
| **page table** | the structure that translates virtual to physical |
| **page walk** | to read a page table from root to leaf |
| **direct map** | the kernel window that shows physical memory at a fixed offset |
| **syscall** | the door from user code to kernel code |
| **credential** | the kernel record of who a process acts as |
| **use-after-free** | use of memory after the allocator frees it |
| **out-of-bounds** | access outside the object bounds |
| **double free** | two frees of one allocation |
| **type confusion** | to read one type as another |
| **race** | state that changes between a check and a use |
| **primitive** | a capability an exploit gives: read, write, or control |
| **leak** | to learn a secret value from the target |
| **ASLR** | random placement of memory regions at load |
| **KASLR** | ASLR for kernel memory |
| **W^X** | memory is writable or executable, never both |
| **CFI** | checks that limit indirect calls to allowed targets |
| **PAC** | a signature bound to one pointer |
| **spray** | to allocate many objects to control a free slot |
| **shaping** | to arrange heap objects before a trigger |
| **gadget** | a short instruction sequence that ends in return |
| **ROP** | execution by chaining gadgets |
| **payload** | the code that runs after the break |
| **loader** | the component that starts the payload |
| **tethered** | needs a computer at each boot |
| **persistent** | survives a reboot without help |
| **panic** | an unrecoverable kernel error that stops the system |

A code name can differ. `prison` in a listing is a `jail` here.
