// 引数：入力画像, 出力PSD, 出力マスクPNG, 方式(plain|refine)
function s(x){return stringIDToTypeID(x);}
function run(inp,outPsd,outMask,mode){
  var log=[]; var old=app.displayDialogs; app.displayDialogs=DialogModes.NO;
  var doc=null;
  try{
    doc=app.open(new File(inp)); doc.activeLayer.isBackgroundLayer=false;
    var t=new Date();
    var d=new ActionDescriptor(); d.putBoolean(s("sampleAllLayers"),false);
    executeAction(s("autoCutout"),d,DialogModes.NO);
    log.push("select "+((new Date()-t)/1000)+"s");
    if(mode=="refine"){
      t=new Date();
      try{
        var r=new ActionDescriptor();
        r.putBoolean(s("refineEdgeAutoRadius"),true);
        r.putUnitDouble(s("refineEdgeBorderRadius"),s("pixelsUnit"),40);
        r.putInteger(s("refineEdgeSmooth"),0);
        r.putUnitDouble(s("refineEdgeFeatherRadius"),s("pixelsUnit"),0);
        r.putUnitDouble(s("refineEdgeContrast"),s("percentUnit"),0);
        r.putUnitDouble(s("refineEdgeChoke"),s("percentUnit"),0);
        r.putBoolean(s("refineEdgeDecontaminate"),false);
        r.putEnumerated(s("refineEdgeOutput"),s("refineEdgeOutput"),s("selectionOutputToSelection"));
        executeAction(s("refineSelectionEdge"),r,DialogModes.NO);
        log.push("refine "+((new Date()-t)/1000)+"s");
      }catch(e){log.push("refine NG: "+e.message);}
    }
    // 選択範囲からレイヤーマスク
    var m=new ActionDescriptor(); m.putClass(s("new"),s("channel"));
    var ref=new ActionReference(); ref.putEnumerated(s("channel"),s("channel"),s("mask")); m.putReference(s("at"),ref);
    m.putEnumerated(s("using"),s("userMaskEnabled"),s("revealSelection"));
    executeAction(s("make"),m,DialogModes.NO); log.push("mask ok");
    var po=new PhotoshopSaveOptions(); doc.saveAs(new File(outPsd),po,true);
    // マスクだけを白黒の画像に書き出す（下に黒、レイヤーを白で塗る）
    var white=new SolidColor(); white.rgb.red=white.rgb.green=white.rgb.blue=255;
    var black=new SolidColor(); black.rgb.red=black.rgb.green=black.rgb.blue=0;
    var top=doc.activeLayer;
    var c=new ActionDescriptor(); var rr=new ActionReference(); rr.putEnumerated(s("channel"),s("channel"),s("RGB")); c.putReference(s("null"),rr); executeAction(s("select"),c,DialogModes.NO);
    doc.selection.selectAll(); doc.selection.fill(white);
    var bl=doc.artLayers.add(); doc.selection.selectAll(); doc.selection.fill(black); bl.move(top,ElementPlacement.PLACEAFTER); doc.selection.deselect();
    doc.flatten(); doc.saveAs(new File(outMask),new PNGSaveOptions(),true); log.push("export ok");
  }catch(e){log.push("NG: "+e.message+" line "+e.line);}
  finally{ if(doc)doc.close(SaveOptions.DONOTSAVECHANGES); app.displayDialogs=old; }
  return log.join(" | ");
}
run(arguments[0],arguments[1],arguments[2],arguments[3]);
