---
date: 2026-12-09
request: Best way to store recipe photos?
output-types: options
scope: narrow
caller: you
---

## Part 1 (narrow): Where to store recipe photos
**TL;DR** A photo storage service is the pick at your size, because it is cheap and shrinks photos for phones by itself. Files on your own server only pay off past about 1 TB of photos.

### options

#### A · A photo storage service ✔ pick for you
```drawing tree
photo service/
  recipes/
    soup.jpg
    soup-small.jpg
```
How it works: The app sends each photo to a service, which stores it and makes smaller copies for phones.
Who uses it: Most small apps (F1).
When it's good: You do not want to look after servers.
What it costs: About $0 to $5 a month at your size (F2).
Read first: [Cloudinary: Getting started](https://cloudinary.com/documentation/how_to_integrate_cloudinary) · primary · 2025-01
**F1** · medium: Small apps mostly use a hosted photo service.
  _Why medium: practitioner sources only._
  - [Indie Hackers: Where do you store images?](https://www.indiehackers.com/post/where-do-you-store-images) · forum · 2024-06
  - [Josh Comeau: Image hosting for side projects](https://www.joshwcomeau.com/blog/image-hosting/) · practitioner · 2024-02
**F2** · high: The free tier of the main services covers a few thousand photos.
  _Why high: two makers' own price pages._
  - [Cloudinary pricing](https://cloudinary.com/pricing) · primary · 2025-03
  - [Imgix pricing](https://www.imgix.com/pricing) · primary · 2025-02

#### B · Files on your own server
```drawing tree
your server/
  photos/
    soup.jpg
```
How it works: The app saves each photo as a file on its own server's disk.
Who uses it: Big apps with their own team (F3).
When it's good: You have a lot of photos and someone to run the servers.
What it costs: Cheap to store, but it takes time to run.
Read first: [DigitalOcean: Storing user uploads](https://docs.digitalocean.com/products/spaces/) · primary · 2024-09
**F3** · medium: Large apps keep photos on their own storage to control cost.
  _Why medium: one primary source and one practitioner._
  - [DigitalOcean: Storing user uploads](https://docs.digitalocean.com/products/spaces/) · primary · 2024-09
  - [Basecamp: Leaving the cloud](https://world.hey.com/dhh/we-stand-to-save-7m-over-five-years-from-our-cloud-exit-53996caa) · practitioner · 2023-10

#### C · Inside the database
```drawing tree
database/
  recipes/
    soup (photo inside)
```
How it works: Each photo is stored inside the recipe's row in the database.
Who uses it: Tiny apps and prototypes (F4).
When it's good: You have only a few photos and want one thing to back up.
What it costs: Free at first, then the database slows down (F4).
Read first: [SQLite: Internal versus external BLOBs](https://www.sqlite.org/intern-v-extern-blob.html) · primary · 2022-03
**F4** · medium: Photos inside the database are fine when small and few, and slow it down as they grow.
  _Why medium: one primary measurement._
  - [SQLite: Internal versus external BLOBs](https://www.sqlite.org/intern-v-extern-blob.html) · primary · 2022-03 ⚠ stale

#### Left out
- Google Photos albums: nobody shows it working for an app's own photos.
- A second photo service: a near-copy of A.

#### Why A
At your size it is the cheapest, and it shrinks photos for phones by itself (F1, F2). You would move to B only past about 1 TB of photos. Best practice was not checked, because what others do would not change the pick.

**What this means for your decision**: Use a photo storage service. It rests on F1 and F2.
