'use client';

import { Search, Filter, ArrowUpDown } from 'lucide-react';
import { useEffect, useState } from 'react';

interface FilterBarProps {
    filter: string;
    setFilter: (filter: string) => void;
    sortBy: string;
    setSortBy: (sort: string) => void;
    search: string;
    setSearch: (search: string) => void;
}

export default function FilterBar({
    filter, setFilter, sortBy, setSortBy, search, setSearch
}: FilterBarProps) {
    const [localSearch, setLocalSearch] = useState(search);

    useEffect(() => {
        const timer = setTimeout(() => {
            setSearch(localSearch);
        }, 300);

        return () => clearTimeout(timer);
    }, [localSearch, setSearch]);

    return (
        <div className="flex flex-col lg:flex-row lg:items-center gap-5 w-full lg:w-auto">
            {/* Refactored Search Input */}
            <div className="flex items-center gap-4 bg-white border border-slate-200 rounded-2xl px-6 py-1 min-w-[320px] focus-within:border-orange-500/30 focus-within:ring-4 focus-within:ring-orange-500/5 transition-all shadow-sm group">
                <Search className="w-5 h-5 text-slate-400 group-focus-within:text-orange-600 group-focus-within:scale-110 transition-all duration-300 flex-shrink-0" />
                <input
                    type="text"
                    placeholder="Search tasks..."
                    className="w-full bg-transparent py-3 text-sm text-slate-900 placeholder-slate-400 focus:outline-none font-semibold"
                    value={localSearch}
                    onChange={(e) => setLocalSearch(e.target.value)}
                />
            </div>

            <div className="flex items-center gap-4">
                {/* Refactored Status Filter Dropdown */}
                <div className="flex items-center gap-3 bg-white border border-slate-200 rounded-2xl px-6 py-1 min-w-[180px] hover:bg-slate-50 hover:border-slate-300 focus-within:border-orange-500/30 transition-all cursor-pointer group shadow-sm">
                    <Filter className="w-4 h-4 text-slate-400 pointer-events-none transition-colors group-hover:text-orange-600 flex-shrink-0" />
                    <select
                        value={filter}
                        onChange={(e) => setFilter(e.target.value)}
                        className="bg-transparent py-3 text-[11px] font-black uppercase tracking-[0.15em] text-slate-500 group-hover:text-slate-900 outline-none cursor-pointer w-full"
                    >
                        <option value="all" className="bg-white">All Status</option>
                        <option value="pending" className="bg-white">Pending</option>
                        <option value="completed" className="bg-white">Completed</option>
                    </select>
                </div>

                {/* Refactored Sort Order Dropdown */}
                <div className="flex items-center gap-3 bg-white border border-slate-200 rounded-2xl px-6 py-1 min-w-[200px] hover:bg-slate-50 hover:border-slate-300 focus-within:border-orange-500/30 transition-all cursor-pointer group shadow-sm">
                    <ArrowUpDown className="w-4 h-4 text-slate-400 pointer-events-none transition-colors group-hover:text-orange-600 flex-shrink-0" />
                    <select
                        value={sortBy}
                        onChange={(e) => setSortBy(e.target.value)}
                        className="bg-transparent py-3 text-[11px] font-black uppercase tracking-[0.15em] text-slate-500 group-hover:text-slate-900 outline-none cursor-pointer w-full"
                    >
                        <option value="created_at" className="bg-white">Date Created</option>
                        <option value="updated_at" className="bg-white">Last Updated</option>
                        <option value="title" className="bg-white">Alphabetical</option>
                    </select>
                </div>
            </div>
        </div>
    );
}
