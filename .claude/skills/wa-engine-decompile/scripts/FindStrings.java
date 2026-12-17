// -postScript FindStrings.java <outFile> <regex> [vtables]
// Lists every defined string matching <regex> (Java regex, case-insensitive) with the functions that
// reference it. With the optional third argument "vtables", also lists every RTTI vftable whose
// class path matches <regex>, with its slots. Read-only; output goes outside the repo.
import ghidra.app.script.GhidraScript;
import ghidra.program.model.symbol.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.address.*;
import ghidra.program.model.mem.*;
import java.io.*;
import java.util.regex.*;

public class FindStrings extends GhidraScript {
  public void run() throws Exception {
    String[] a = getScriptArgs();
    PrintWriter w = new PrintWriter(new FileWriter(a[0]));
    Pattern p = Pattern.compile(a[1], Pattern.CASE_INSENSITIVE);
    FunctionManager fm = currentProgram.getFunctionManager();
    ReferenceManager rm = currentProgram.getReferenceManager();
    DataIterator di = currentProgram.getListing().getDefinedData(true);
    while (di.hasNext()) {
      Data d = di.next();
      if (!d.hasStringValue()) continue;
      String v = String.valueOf(d.getValue());
      if (v.startsWith(".?A") || !p.matcher(v).find()) continue;
      StringBuilder sb = new StringBuilder();
      for (Reference r : rm.getReferencesTo(d.getAddress())) {
        Function f = fm.getFunctionContaining(r.getFromAddress());
        sb.append(" | ").append(r.getFromAddress()).append(' ')
          .append(f == null ? "-" : f.getName(true) + "@" + f.getEntryPoint());
      }
      w.println(d.getAddress() + " \"" + v.replace("\n", "\\n") + "\"" + sb);
    }
    if (a.length > 2 && a[2].equals("vtables")) {
      SymbolTable st = currentProgram.getSymbolTable();
      Memory mem = currentProgram.getMemory();
      SymbolIterator it = st.getAllSymbols(true);
      while (it.hasNext()) {
        Symbol s = it.next();
        if (!s.getName().equals("vftable") || !p.matcher(s.getName(true)).find()) continue;
        w.println("== " + s.getName(true) + " @ " + s.getAddress());
        for (int i = 0; i < 120; i++) {
          Address t;
          try { t = s.getAddress().getNewAddress(mem.getLong(s.getAddress().add(i * 8L))); } catch (Exception e) { break; }
          Function f = fm.getFunctionAt(t);
          if (f == null) break;
          w.println("  [" + i + "] " + t + " " + f.getName(true));
          if (i > 0) { Symbol n = st.getPrimarySymbol(s.getAddress().add(i * 8L)); if (n != null && n.getName().equals("vftable")) break; }
        }
      }
    }
    w.close();
    println("done " + a[0]);
  }
}
