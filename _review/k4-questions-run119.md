# teamai validation questions, run 119

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | The tool registry (`src/tool-registry.ts`, built by `makeToolRegistry` in `packages/tool-core/src/registry.ts`) exposes an `ids` list. Which names does `ids` contain, and which names does it leave out even when a team declares them as tool instances? |
| 2 | 1 (component responsibility) | In `src/tool-instances.ts`, which function publishes the instance table that the registry's lookups read, and what does that function hand to the registry module? |
| 3 | 1 (component responsibility) | A member's personal tool instance can be a single YAML file or a folder. Which constant names the marker file a folder must hold to count as an instance, and in which module is the marker table that constant comes from defined? |
| 4 | 2 (call relationships) | Trace what teamai code does when it calls `baseDescriptorOf(name)` for a name that a team declared as a tool instance extending a shipped tool. List the functions it calls, in order, down to the table read. |
| 5 | 2 (call relationships) | When `runsSteps(name)` runs, which lookups does it make, and which value does it compare against which list to decide its result? |
| 6 | 3 (allowed or refused) | A team repo's `tools` folder is a symbolic link to a folder elsewhere. Does teamai use the tool instances inside that folder? What does it tell the user, and does that stop the command? |
| 7 | 3 (allowed or refused) | A member runs `teamai list --json --source local` in an initialized checkout. Does it print the JSON resource listing? What exit status does it end with? |
| 8 | 4 (where data is stored) | On disk, where does teamai look for a member's own tool instances, and does any code path in the CLI write files to that location? |
| 9 | 4 (where data is stored) | A team wants a tool instance named `acme-claude` that is active only for the namespace `backend`. In which path of the team repo must its YAML file go? |
| 10 | 5 (error or failure) | The registry's descriptor lookup is called with the string `'constructor'`, which is not a tool id. What value comes back, and would a caller's `=== undefined` check catch it? |
| 11 | 5 (error or failure) | A member writes the same tool instance name twice in their own tools directory, once as a YAML file and once as a folder holding the marker file. What does teamai do with that name, and what message does it show? |
| 12 | 6 (knowledge boundary) | A user types `teamai nosuchcommand`, a name the root program does not register. Which exit status does the process end with, and does any teamai source code set or change that value? |
