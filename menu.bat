@echo off

echo.
echo Nazwa projektu: Wagony, XXX OI, etap II
echo Autor: Kamil Sitko
echo.

:menu
echo 1. Uruchom Program
echo 2. Wyswietl opis zadania
echo 3. Exit
echo.

set /p choice=Wybierz opcje 1-3 

if %choice%==1 goto opcja1
if %choice%==2 goto opcja2
if %choice%==3 goto exit
echo Wybrano niewlasciwa opcje
goto menu

:opcja1
set COUNT=1
if exist raport.html DEL raport.html
if not exist out mkdir out
for %%F in (in\*.txt) do (
    call :process_file "%%F"
    set /a COUNT+=1
)
call python raport.py
pause
echo.
goto menu

:process_file
set INPUT_FILE=%~1
set OUTPUT_FILE=%out\out%COUNT%.txt
call wagony.exe %INPUT_FILE% out\out%COUNT%.txt
goto :EOF


:opcja2
echo Na jednowymiarowym torze stoi n wagonow. Poczatkowo zadne dwa wagony nie sa polaczone.
echo W kazdym ruchu mozna polaczyc dwie grupy polaczonych wagonow stojace obok siebie,
echo jesli tylko liczby wagonow w tych grupach nie roznia sie o wiecej niz d.
echo Czas wykonania takiego polaczenia zalezy od liczb wagonow w laczonych grupach.
echo Zadaniem jest polaczenie wszystkich grup w jeden pociag zlozony z n wagonow.
echo Koszt polaczenia grupy zlozonej z w wagonow z grupa zlozona z v wagonow
echo jest wyrazony funkcja (aw + bv) mod 1001.
echo.
goto menu

:exit

