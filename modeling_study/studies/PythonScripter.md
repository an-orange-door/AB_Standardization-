# Study (short): AB::PythonScripter::1.0 ("AB Python Scripter")

Source `Sops/Utilities/AB.PythonScripter.1.0.hda` (2 nodes). Network `networks/PythonScripter.md`; check clean.
Pass 2, group D.

**What it does.** A pass-through `null1` with two parms: `parm` (string, label "Label") holding Python source, and
`parm2` "Run" button whose callback is `exec(kwargs['node'].parm('parm').eval())`. It runs arbitrary Python typed
into the string when the button is pressed; it does not cook geometry.

**Assessment.** Not a modeling tool; a convenience for scene scripting. Risks: arbitrary `exec` of stored text
(anything saved in a hip runs with the user's permissions when the button is pressed), anonymous parm names/labels,
no error handling. For a shipped library this should be removed or replaced by a Python SOP / shelf tool with a
designed purpose (inference about intended use: quick one-off scene fixes).

**Contract.** Consumes and emits input 0 unchanged (null; inferred — no input is wired to `null1` in the extract,
so the output is empty geometry). No attributes.
