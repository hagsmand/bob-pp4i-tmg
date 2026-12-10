REFERENCE SOLUTION FOR LAB 3 (facilitator only)

This is what Lab 3 should end with. Do not hand it out before step 5 of the lab.

api/   the Node.js fee service. No packages. Port 3001.
         cd api
         npm test       (7 tests, all pass)
         npm start
web/   the React page, built with Vite.
         cd web
         npm install
         npm run dev    (open http://localhost:5173)

The service follows the OFFICIAL tariff (90 free minutes, maximum 250).
A move that copies the RPG code exactly has 60 and 200 in fee.js (FREE_MINUTES and MAX_FEE).
With those two numbers, 5 of the 7 tests fail. That is step 3 and step 4 of the lab.
