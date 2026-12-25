# Price watcher settings

Change the polling interval and edit the watch list at [localhost:3000](http://localhost:3000). The React app talks to the local API on port 8001. The worker reads its login credentials from the backend environment.

Start the API using the [project setup instructions](../README.md), then run these commands in `youyou_react`.

~~~sh
npm ci
npm start
~~~

Run `npm test -- --watchAll=false` for a single test pass or `npm run build` to produce static files.
