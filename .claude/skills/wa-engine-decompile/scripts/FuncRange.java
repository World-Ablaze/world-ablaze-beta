// -postScript FuncRange.java <outFile> <startHex> <endHex>
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import ghidra.program.model.address.*;
import java.io.*;
public class FuncRange extends GhidraScript {
  public void run() throws Exception {
    String[] a=getScriptArgs();
    PrintWriter w=new PrintWriter(new FileWriter(a[0]));
    AddressSet s=new AddressSet(toAddr(a[1]),toAddr(a[2]));
    for (Function f: currentProgram.getFunctionManager().getFunctions(s,true)) {
      StringBuilder c=new StringBuilder();
      for (Function g: f.getCallingFunctions(monitor)) c.append(g.getEntryPoint()).append(' ');
      StringBuilder e=new StringBuilder();
      for (Function g: f.getCalledFunctions(monitor)) e.append(g.getEntryPoint()).append(' ');
      w.println(f.getEntryPoint()+" size="+f.getBody().getNumAddresses()+" "+f.getName(true)+" | callers: "+c+"| callees: "+e);
    }
    w.close();
  }
}
