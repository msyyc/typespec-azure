import path from "node:path";
import { registerHooks } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";

export function installPackageBindings(runtime) {
  const root = pathToFileURL(path.join(runtime.specsRoot, "package.json")).href;
  const names = runtime.packages.map((item) => item.name).sort((a, b) => b.length - a.length);
  registerHooks({
    resolve(specifier, context, nextResolve) {
      if (names.some((name) => specifier === name || specifier.startsWith(name + "/"))) {
        return nextResolve(specifier, { ...context, parentURL: root });
      }
      return nextResolve(specifier, context);
    },
  });
  function canonical(file) {
    const original = file.startsWith("file:") ? fileURLToPath(file) : file;
    const windows = original.replaceAll("/", "\\");
    let selected;
    for (const record of runtime.packages) {
      const marker = "\\node_modules\\" + record.name.replaceAll("/", "\\");
      const index = windows.toLowerCase().lastIndexOf(marker.toLowerCase());
      if (index >= 0) {
        const rest = windows.slice(index + marker.length);
        if (!rest || rest.startsWith("\\")) {
          if (!selected || index > selected.index) {
            selected = { index, target: record.originalStoreRoot + rest };
          }
        }
      }
    }
    return selected?.target ?? original;
  }
  return {
    canonical,
    host(base) {
      return {
        ...base,
        realpath: (file) => base.realpath(canonical(file)),
        stat: (file) => base.stat(canonical(file)),
        readFile: (file) => base.readFile(canonical(file)),
        readDir: (file) => base.readDir(canonical(file)),
        getJsImport: (file) => base.getJsImport(canonical(file)),
      };
    },
  };
}
