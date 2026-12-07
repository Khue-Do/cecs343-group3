# cecs343-group3

Ticket Purchasing Web Application. The application would act as the distribution website for events.
It is for event organizers to sell tickets to their events and ticket purchasers to search for events and buy tickets. 

##

|Coordinator|Khue Do|Khue-do|
|-|-|-|
|DEVOPS AND CI OWNER|Vanessa Garcia-Cruz|vanessagarciacruz|
|QA LEAD|Tyler Lay|Tlay2|
|UX LEAD|Leanne Larriva|llarriva|
|DOCUMENTATION AND VERIFICATION LOG LEAD|Gabriel Lester|Weedle203|

## Planned Ideas:

\-Create a storage that hold the tickets and corresponds the pricing and seats

\-Generate account for venues that sell tickets

\-Various search filters

## Verification debt

| Verification Debt | Computation Day |
| --- | --- |
| minor 1 | 11/6/2026 |

## Licensing:
MIT License

Pytest License: The MIT License (MIT)

Copyright (c) 2004 Holger Krekel and others

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

If we publish this project, MIT license requires us to keep the copyright notice.

## Coverage
Last M3 CI run: 87% (command: `pytest --cov=. --cov-report=term`) 
Latest M4 Actions CI run: 88% (52 tests passed) (Command: `pytest --cov=. --cov-report=term`)


## Running Tests and App Instructions (in a new Codespace):
python -m pytest
python web_app.py
##Then open the app in browser using the pop up notification or Ports tab
