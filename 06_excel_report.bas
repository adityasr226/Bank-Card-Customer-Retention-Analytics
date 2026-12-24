' Excel: open scores.csv, save as .xlsm, Alt+F11, File > Import this module, run BuildReport
Sub BuildReport()
    Dim src As Range, ws As Worksheet, pt As PivotTable
    Set src = ActiveSheet.Range("A1").CurrentRegion
    Set ws = Worksheets.Add
    ws.Name = "Summary"
    Set pt = ActiveWorkbook.PivotCaches.Create(xlDatabase, src) _
        .CreatePivotTable(ws.Range("A3"), "RiskPivot")
    pt.PivotFields("risk_band").Orientation = xlRowField
    pt.AddDataField pt.PivotFields("customer_id"), "Customers", xlCount
    pt.AddDataField pt.PivotFields("churned"), "Churn rate", xlAverage
    pt.PivotFields("Churn rate").NumberFormat = "0.0%"
    ws.Range("A1").Value = "Customer Retention Summary"
    ws.Range("A1").Font.Bold = True
End Sub
