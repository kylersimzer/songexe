' songexe launcher: starts a small local server for this folder (only reachable from this computer)
' if one isn't already running, then opens songexe in its own app window.
Option Explicit
Dim sh, fso, dir, up, http, browser, url
Set sh = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
dir = fso.GetParentFolderName(WScript.ScriptFullName)
url = "http://127.0.0.1:5288/index.html"

up = False
On Error Resume Next
Set http = CreateObject("MSXML2.ServerXMLHTTP.6.0")
http.setTimeouts 400, 400, 400, 400
http.open "GET", "http://127.0.0.1:5288/manifest.webmanifest", False
http.send
If Err.Number = 0 Then up = (http.status = 200)
Err.Clear
On Error GoTo 0

If Not up Then
  Dim py
  py = FindPythonw()
  If py = "" Then
    MsgBox "songexe needs Python to run its little local server, and none was found." & vbCrLf & _
      "Install it from python.org, then open songexe again.", vbExclamation, "songexe"
    WScript.Quit 1
  End If
  sh.Run """" & py & """ """ & dir & "\songexe-server.pyw""", 0, False
  WScript.Sleep 900
End If

' a windowless Python, wherever it is installed: Python's own folders aren't always on the PATH
Function FindPythonw()
  Dim tries, t, base, fd, p
  FindPythonw = ""
  tries = Array(sh.ExpandEnvironmentStrings("%LOCALAPPDATA%") & "\Programs\Python\Launcher\pyw.exe", _
    sh.ExpandEnvironmentStrings("%WINDIR%") & "\pyw.exe")
  For Each t In tries
    If fso.FileExists(t) Then FindPythonw = t: Exit Function
  Next
  For Each base In Array(sh.ExpandEnvironmentStrings("%LOCALAPPDATA%") & "\Programs\Python", sh.ExpandEnvironmentStrings("%ProgramFiles%"))
    If fso.FolderExists(base) Then
      For Each fd In fso.GetFolder(base).SubFolders
        p = fd.Path & "\pythonw.exe"
        If LCase(Left(fd.Name, 6)) = "python" And fso.FileExists(p) Then FindPythonw = p
      Next
    End If
  Next
  If FindPythonw <> "" Then Exit Function
  On Error Resume Next ' last resort: whatever the PATH holds
  p = sh.Exec("where pythonw").StdOut.ReadLine()
  If Err.Number = 0 And fso.FileExists(p) Then FindPythonw = p
  On Error GoTo 0
End Function

' open the installed songexe app (its own window, icon and taskbar button); if it was uninstalled,
' fall back to a plain app window in Chrome or Edge
Dim proxy, appId, appDir
appId = "mjiojcebjghpnkjkchknclhcnnfikbnn"
proxy = sh.ExpandEnvironmentStrings("%ProgramFiles%") & "\Google\Chrome\Application\chrome_proxy.exe"
appDir = sh.ExpandEnvironmentStrings("%LOCALAPPDATA%") & "\Google\Chrome\User Data\Default\Web Applications\_crx_" & appId
If fso.FileExists(proxy) And fso.FolderExists(appDir) Then
  sh.Run """" & proxy & """ --profile-directory=Default --app-id=" & appId, 1, False
Else
  browser = sh.ExpandEnvironmentStrings("%ProgramFiles%") & "\Google\Chrome\Application\chrome.exe"
  If Not fso.FileExists(browser) Then browser = sh.ExpandEnvironmentStrings("%ProgramFiles(x86)%") & "\Microsoft\Edge\Application\msedge.exe"
  sh.Run """" & browser & """ --app=" & url, 1, False
End If
