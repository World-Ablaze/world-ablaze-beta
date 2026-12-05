// -postScript Decomp.java <outDir> <addr|name> [<addr|name> ...]
// Writes <outDir>/<entry>.c (decompiled C + callers + callees header). Output must stay outside the repo.
import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.address.*;
import ghidra.program.model.symbol.*;
import java.io.*;
import java.util.*;

public class Decomp extends GhidraScript {
  public void run() throws Exception {
    String[] a = getScriptArgs();
    String out = a[0];
    new File(out).mkdirs();
    DecompInterface di = new DecompInterface();
    di.openProgram(currentProgram);
    FunctionManager fm = currentProgram.getFunctionManager();
    for (int i = 1; i < a.length; i++) {
      Function f = null;
      try { Address ad = toAddr(a[i]); f = fm.getFunctionContaining(ad); } catch (Exception e) {}
      if (f == null) { for (Function g : fm.getFunctions(true)) if (g.getName(true).equals(a[i]) || g.getName().equals(a[i])) { f = g; break; } }
      if (f == null) { println("NOTFOUND " + a[i]); continue; }
      DecompileResults r = di.decompileFunction(f, 300, monitor);
      PrintWriter w = new PrintWriter(new FileWriter(out + "/" + f.getEntryPoint() + ".c"));
      w.println("// " + f.getName(true) + " @ " + f.getEntryPoint() + " size=" + f.getBody().getNumAddresses());
      w.print("// callers:");
      for (Function c : f.getCallingFunctions(monitor)) w.print(" " + c.getName(true) + "@" + c.getEntryPoint());
      w.println();
      w.print("// callees:");
      for (Function c : f.getCalledFunctions(monitor)) w.print(" " + c.getName(true) + "@" + c.getEntryPoint());
      w.println();
      w.println(r.decompileCompleted() ? r.getDecompiledFunction().getC() : "// DECOMPILE FAILED " + r.getErrorMessage());
      w.close();
      println("OK " + f.getEntryPoint() + " " + f.getName(true));
    }
    di.dispose();
  }
}
