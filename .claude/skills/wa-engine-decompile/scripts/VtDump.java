// -postScript VtDump.java <outFile> <ClassName>...  dumps vtable slots of classes by RTTI name
import ghidra.app.script.GhidraScript;
import ghidra.program.model.symbol.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.address.*;
import java.io.*;
public class VtDump extends GhidraScript {
  public void run() throws Exception {
    String[] a=getScriptArgs(); PrintWriter w=new PrintWriter(new FileWriter(a[0]));
    SymbolTable st=currentProgram.getSymbolTable(); FunctionManager fm=currentProgram.getFunctionManager();
    for (int k=1;k<a.length;k++) for (Symbol s: st.getSymbols("vftable")) {
      if (!s.getParentNamespace().getName(true).equals(a[k])) continue;
      w.println("== "+a[k]+" @ "+s.getAddress());
      for (int i=0;i<80;i++){ Address t; try{ t=s.getAddress().getNewAddress(currentProgram.getMemory().getLong(s.getAddress().add(i*8L)));}catch(Exception e){break;}
        Function f=fm.getFunctionAt(t); if(f==null) break; w.println("  ["+i+"] "+t+" "+f.getName(true)+" size="+f.getBody().getNumAddresses());
        if(i>0){Symbol n=st.getPrimarySymbol(s.getAddress().add(i*8L)); if(n!=null&&n.getName().equals("vftable"))break;}}
    }
    w.close();
  }
}
