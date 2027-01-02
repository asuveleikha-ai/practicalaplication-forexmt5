//+------------------------------------------------------------------+
//| vira_market_export.mq5                                           |
//| Menulis bid+_digits instrumen ke Common\Files\vira_market.json   |
//| Skema sama dengan W26: source MT5, updated_at ISO UTC (TimeGMT)  |
//+------------------------------------------------------------------+
#property copyright "VIRA-MID"
#property version   "1.00"
#property strict

input int InpTimerSeconds = 15;

string g_bases[8]   = {"XAUUSD","XAGUSD","EURUSD","GBPUSD","USDJPY","AUDUSD","WTI","BTCUSD"};
string g_wti[4]     = {"USOIL","XTIUSD","WTIUSD","WTI"};

//+------------------------------------------------------------------+
int OnInit()
  {
   if(!EventSetTimer(InpTimerSeconds))
     {
      Print("EventSetTimer gagal");
      return(INIT_FAILED);
     }
   OnTimer();
   return(INIT_SUCCEEDED);
  }

//+------------------------------------------------------------------+
void OnDeinit(const int reason)
  {
   EventKillTimer();
  }

//+------------------------------------------------------------------+
// Cari simbol broker: exact -> prefix (suffix broker) -> mengandung
string FindSymbol(const string base)
  {
   int total = SymbolsTotal(true);
   for(int pass=0; pass<3; pass++)
     {
      for(int i=0; i<total; i++)
        {
         string nm = SymbolName(i, true);
         if(pass==0 && nm==base)                return(nm);
         if(pass==1 && StringFind(nm, base)==0) return(nm);
         if(pass==2 && StringFind(nm, base)>=0) return(nm);
        }
     }
   return("");
  }

//+------------------------------------------------------------------+
string ResolveTarget(const string base)
  {
   if(base!="WTI")
      return(FindSymbol(base));
   for(int i=0; i<4; i++)
     {
      string nm = FindSymbol(g_wti[i]);
      if(nm!="") return(nm);
     }
   return("");
  }

//+------------------------------------------------------------------+
string IsoUtcNow()
  {
   MqlDateTime gt;
   TimeToStruct(TimeGMT(), gt);
   return(StringFormat("%04d-%02d-%02dT%02d:%02d:%02dZ",
                       gt.year, gt.mon, gt.day, gt.hour, gt.min, gt.sec));
  }

//+------------------------------------------------------------------+
void OnTimer()
  {
   string entries = "";
   int   count    = 0;

   for(int b=0; b<8; b++)
     {
      string target = ResolveTarget(g_bases[b]);
      if(target=="")
        {
         Print("simbol tidak ketemu, dilewati: ", g_bases[b]);
         continue;
        }
      if(!SymbolSelect(target, true))
        {
         Print("SymbolSelect gagal, dilewati: ", target);
         continue;
        }
      MqlTick tick;
      if(!SymbolInfoTick(target, tick))
        {
         Print("tick tidak tersedia, dilewati: ", target);
         continue;
        }
      long digits = SymbolInfoInteger(target, SYMBOL_DIGITS);
      if(count>0) entries += ",\r\n";
      entries += StringFormat("    {\"symbol\": \"%s\", \"price\": %s, \"digits\": %d}",
                              g_bases[b],
                              DoubleToString(tick.bid, (int)digits),
                              (int)digits);
      count++;
     }

   if(count==0)
     {
      Print("tidak ada simbol terbaca, file tidak ditulis");
      return;
     }

   string json = "{\r\n";
   json += "  \"source\": \"MT5\",\r\n";
   json += "  \"updated_at\": \"" + IsoUtcNow() + "\",\r\n";
   json += "  \"instruments\": [\r\n";
   json += entries + "\r\n";
   json += "  ]\r\n";
   json += "}\r\n";

   int h = FileOpen("vira_market.json",
                    FILE_WRITE|FILE_TXT|FILE_ANSI|FILE_COMMON);
   if(h==INVALID_HANDLE)
     {
      Print("FileOpen gagal, error=", GetLastError());
      return;
     }
   FileWriteString(h, json);
   FileClose(h);
   Print("vira_market.json ditulis, instruments=", count);
  }
//+------------------------------------------------------------------+
