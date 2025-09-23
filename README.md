# Issue Tracker — Frontend (Next.js)

A modern React + TypeScript UI for the Issue Tracker assignment.  
Implements search, filters, sorting, pagination, create/update, and an issue detail view with raw JSON.

> This README is for the **frontend** only. The backend has its own README.

---

## ✨ Features

- **Issues List**: columns `id`, `title`, `status`, `priority`, `assignee`, `updatedAt`
- **Search & Filters**: search by title; filter by status/priority/assignee
- **Sorting**: click any column header (toggles asc/desc)
- **Pagination**: page + pageSize controls
- **Create Issue**: via **modal** and a dedicated page (`/issues/new`)
- **Issue Detail**: `/issues/:id` with a copyable **Raw JSON** viewer
- **Clean UI**: TailwindCSS, responsive, accessible

---

## 🧱 Tech Stack

- **Next.js 13+ (App Router)**
- **React + TypeScript**
- **TailwindCSS**
- Native **Fetch API** for backend calls

---

## 📁 Project Structure (key files)

